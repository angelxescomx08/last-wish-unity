"""Animated pixel-art illustrations for the combo cards any hero can find (Domain ComboContent; 88x64, 24 frames at 12 fps, seamless
loop). See combo_art.py for the shared bits and docs/art-style.md for the vocabulary (block is blue, wishes and victory are gold).
  carrerilla            Carrerilla (tras 3 cartas): three standing cards fall like dominoes and push a fourth out of its pile.
  puno_cerrado          Puño Cerrado (no descartas): the wind that empties a hand blows, and the fist does not let go.
  atajo                 Atajo (cuesta 1 menos): a light walks the long road, then cuts straight up the hill and keeps a crystal.
  corazonada            Corazonada (la de mayor rareza): a heart on a chain swings over the cards and stops on the golden one.
  quemar_las_naves      Quemar las Naves (agota tu descarte): two ships with cards for sails burn and their embers build a ward.
  mano_llena            Mano Llena (10 en la mano): ten cards open one after another into a full fan.
  reflejo_roto          Reflejo Roto (copia una carta): a card before a cracked mirror; its twin of glass steps out.
  decima_campanada      Décima Campanada (décima carta): ten lights go on round a bell; at the tenth it tolls over everyone.
  primer_deseo          Primer Deseo (cadena): a coin falls in the well and the first of three stars comes up.
  segundo_deseo         Segundo Deseo (cadena): the second star comes down as a dome of light over a small flame.
  ultimo_deseo          Último Deseo (50 a todos cada turno): the third star joins the others and the sky comes down.
  esperar_al_alba       Esperar al Alba (5 turnos): five candles burn out one by one and the sun rises on an empty field.
  los_cinco_sellos      Los Cinco Sellos (gana el combate): five seals light up on a great door and it opens.
  sello                 Sello: a stone seal with its rune, one of five, wrapped in a ward.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, ellipse_ring, flame, twinkling_stars
from warrior_art import shake
from rogue_pool_art import mana_drop
from rogue_pool_art_2 import paint_card
from rogue_pool_art_3 import card_table, card_rot, belfry
from rogue_pool_art_4 import nebula, mirror_hall, wishing_plaza, well, CA_WELL, gambling_den
from rogue_pool_art_5 import type_card, fortune_temple, arcane_chamber, ballroom, cellar
from rogue_pool_art_6 import gold_hall, lake_night
from warrior_pool_art import foe_sigil, KW, LW
from warrior_pool_art_3 import standing_stones
from warrior_pool_art_4 import ward_n, dome, mountain_top, mountain_shrine
from mage_pool_art import KG, LG, lerp, smoke
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB
from combo_art import VIO, CYA, STONE, ring, burst, last_hit

DOWN = hexc('#b08a4a')


def wish_star(c, g, x, y, r, lit=1.0, turn=0.0, glow=0.7, alpha=1.0):
    """A five-pointed star of gold, faceted; unlit, it is the hollow of one."""
    pts = [(x + math.cos(-math.pi / 2 + turn + i * math.pi / 5) * (r if i % 2 == 0 else r * 0.45), y + math.sin(-math.pi / 2 + turn + i * math.pi / 5) * (r if i % 2 == 0 else r * 0.45)) for i in range(10)]
    m = c.poly(pts)
    c.put(outline_mask(m), K['ink'], alpha)
    if lit < 0.5:
        c.put(m, hexc('#1c1836'), alpha); c.put(m & ~erode(m), VIO[2], alpha)
        return m
    c.put(m, GOLD[1], alpha)
    for i in range(0, 10):
        f_ = c.poly([(x, y), pts[i], pts[(i + 1) % 10]])
        c.put(f_ & m, GOLD[0] if i % 2 == 0 else GOLD[2], alpha)
    c.put(c.disc(x, y, max(0.8, r * 0.2)), K['white'], alpha); g.add(dilate(m), LG['gold'], glow * alpha)
    return m


def wishes(c, g, n, f=-99, born=0):
    """The three stars of the chain at the top of the picture, n of them lit."""
    for i in range(3):
        x, y = 31.0 + i * 13, 8.0 if i != 1 else 6.0
        wish_star(c, g, x, y, 4.6, 1.0 if i < n else 0.0, glow=0.5)
        if i == n - 1:
            flash_star(c, g, f, born, x, y, 13, GOLD, LG['gold'], 1.6)


# ---------------------------------------------------------------------------------------- Carrerilla
CA_START = 4


def carrerilla_frame(f):
    t = f / FRAMES
    c, g = blank()
    gambling_den(c, g, t)
    c.put(c.rect(0, 52, 87, 63), hexc('#2a1a2e')); c.put(c.rect(0, 52, 87, 52), hexc('#5c3a4c'))
    xs = (14.0, 27.0, 40.0)
    up = 1.0 if f < 19 else 0.0
    for i, x in enumerate(xs):                                        # one, two, three
        b = CA_START + i * 3
        lean = 0.0 if f < b else min(1.0, (f - b + 1) / 3.0) if f < 19 else max(0.0, 1 - (f - 18) / 5.0)
        ang = ease_in_out(lean) * 0.92 if lean > 0 else 0.0
        h, w = 21, 13
        bx, by = x + w / 2.0 - 3, 51.0                                # it falls over its right foot
        co, si = math.cos(ang), math.sin(ang)
        P = lambda lx, ly: (bx + lx * co - ly * si, by + lx * si + ly * co)
        card = c.poly([P(-w, 0), P(0, 0), P(0, -h), P(-w, -h)])
        c.put(outline_mask(card), K['ink']); c.put(card, GOLD[1]); inn = erode(card); c.put(inn, (KW['crim2'], BLUE[2], KW['crim2'])[i]); c.put(inn & ~shift(inn, 1, 1), (KW['crim4'], BLUE[1], KW['crim4'])[i])
        cx, cy = P(-w / 2.0, -h / 2.0); d = (np.abs(c.x - cx) + np.abs(c.y - cy)) <= 3; c.put(d & inn, K['white']); g.add(card, LG['gold'], 0.35 if 0 < lean < 1 else 0.05)
        if f == b + 2 or f == b + 3:
            burst(c, g, f, b + 2, x + 18, 40 + 4 * (i % 2), WARM, LG['gold'], 6501 + i, arm=8, count=6, reach=6)
        for j in range(3):
            if f >= b and f < b + 4:
                m = c.line(x - 4 + j * 2, 30 + j * 5, x + 6 + j * 2, 29 + j * 5); c.put(m, GOLD[0], 0.45); g.add(m, LG['gold'], 0.3)
    for i in range(4):                                                # the pile they hit
        paint_card(c, g, 66 - i * 1.4, 45 - i * 1.7, 1.0, size=1.45, glow=0.2)
    a = f - (CA_START + 9)
    if 0 <= a <= 9:                                                   # one more card
        u = min(1.0, a / 5.0); px, py = lerp(62, 74, u), lerp(39, 17, ease_out(u)); k = 1.0 if a < 8 else 0.5
        paint_card(c, g, px, py, abs(math.cos(u * 2 * math.pi)) * 0.85 + 0.15, glow=1.0, size=1.5, alpha=k)
        for j in range(4):
            m = c.pixel(px - 3 + j * 2, py + 13 + (j % 2) * 3); c.put(m, CYA[0], k); g.add(m, L['cyan'], 0.8)
    burst(c, g, f, CA_START + 9, 60, 38, CYA, L['cyan'], 6507, arm=17, count=16, reach=16)
    finish(c, g, t, 6509, GOLD[0], CYA[1], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Puño Cerrado
def puno_cerrado_frame(f):
    t = f / FRAMES
    c, g = blank()
    mountain_shrine(c, g, t)
    gust = max(0.0, math.sin(t * 2 * math.pi)) ** 0.6 if f < 12 else 0.0
    x, y = 42.0, 42.0
    for i in range(9):                                                # the wind that takes the cards of every hand
        yy = 6 + i * 6.4; xx = 100 - ((t * (2 + i % 2) + i * 0.31) % 1.0) * 124; ln = 8 + i % 3 * 5
        m = c.line(xx, yy, xx + ln, yy + math.sin(i + t * 4 * math.pi) * 1.5); c.put(m, hexc('#bcd3ea'), 0.25 + 0.5 * gust); g.add(m, LB, 0.3 * gust)
    for i in range(3):                                                # other cards fly away
        u = (t + i / 3.0) % 1.0; px = 92 - u * 108; py = 12 + i * 13 + math.sin(u * 7 + i) * 5
        card_rot(c, g, px, py, u * 9 + i, size=0.9, alpha=0.45, lit=0.0)
    for i in range(5):                                                # these do not
        ang = (i - 2) * 0.27 - 0.13 * gust - 0.05 * gust * math.sin(f * 2.6 + i)
        px, py = x + math.sin(ang) * 25, y - math.cos(ang) * 25 + 4
        card_rot(c, g, px, py, ang, size=1.65, lit=0.35 + 0.65 * gust)
    sh = round(math.sin(f * 3.1) * gust)
    fx, fy = x + sh, y + 5
    arm = c.poly([(fx - 9, fy + 8), (fx + 9, fy + 8), (fx + 12, 64), (fx - 12, 64)]); c.put(outline_mask(arm), K['ink']); c.put(arm, KW['plate1']); c.put(arm & (c.x < fx - 3), KW['plate2']); c.put(arm & (((c.y - fy) % 5) < 1), KW['plate0'])
    cuff = c.rect(int(fx) - 11, int(fy) + 9, int(fx) + 11, int(fy) + 12); c.put(outline_mask(cuff), K['ink']); c.put(cuff, GOLD[1]); c.put(cuff & (c.y < fy + 10.5), GOLD[0])
    hand = c.poly([(fx - 12, fy - 6), (fx - 9, fy - 9), (fx + 10, fy - 9), (fx + 13, fy - 5), (fx + 12, fy + 7), (fx + 8, fy + 10), (fx - 8, fy + 10), (fx - 12, fy + 6)])
    c.put(outline_mask(hand), K['ink']); c.put(hand, KW['plate2']); c.put(hand & (c.y > fy + 4), KW['plate1'])
    for i in range(4):                                                # four knuckles and a thumb across
        kx = fx - 8.5 + i * 5.8; fg = (np.abs(c.x - kx) <= 2.6) & (c.y >= fy - 9) & (c.y <= fy + 1.5); c.put(outline_mask(fg) & hand, K['ink']); c.put(fg, KW['plate2']); c.put(fg & (c.y < fy - 5), KW['plate3']); c.put(fg & (np.abs(c.y - fy + 2.5) < 0.6), KW['plate0'])
    th = c.poly([(fx - 11, fy + 1), (fx + 4, fy + 1), (fx + 7, fy + 3.5), (fx + 4, fy + 6), (fx - 10, fy + 6)]); c.put(outline_mask(th), K['ink']); c.put(th, KW['plate3']); c.put(th & (c.y > fy + 4), KW['plate1'])
    gem = c.disc(fx, fy + 10.5, 2.2); c.put(gem, CYA[1]); c.put(c.pixel(fx - 1, fy + 9.5), K['white']); g.add(dilate(gem), L['cyan'], 0.6 + 0.6 * gust)
    if gust > 0.2:
        ring(c, g, fx, fy, 19 + 2 * math.sin(f * 1.5), BLUE[1], LB, 0.7 * gust, 0.8, 0.9)
    flash_star(c, g, f, 13, fx + 3, fy - 7, 15, GOLD, LG['gold'], 1.5)
    finish(c, g, t, 6515, BLUE[1], GOLD[0], LB)
    return c, g


# ---------------------------------------------------------------------------------------- Atajo
ROAD = ((6, 56), (30, 57), (47, 53), (38, 47), (18, 44), (13, 39), (30, 35), (54, 36), (70, 32), (62, 26), (45, 23), (55, 17), (70, 14))


def road_at(u):
    seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(ROAD, ROAD[1:])]
    d = u * sum(seg)
    for (a, b), s in zip(zip(ROAD, ROAD[1:]), seg):
        if d <= s:
            return lerp(a[0], b[0], d / s), lerp(a[1], b[1], d / s)
        d -= s
    return ROAD[-1]


def atajo_frame(f):
    t = f / FRAMES
    c, g = blank()
    mountain_top(c, g, t)
    hill = c.poly([(0, 64), (0, 46), (14, 32), (34, 24), (52, 12), (66, 8), (80, 12), (88, 22), (88, 64)])
    c.put(outline_mask(hill), K['ink']); c.put(hill, hexc('#1b2a3a')); c.put(hill & ~shift(hill, 1, 2), hexc('#3d5a70')); c.put(hill & (((c.x * 3 + c.y * 5) % 23) < 1), hexc('#2c4254'))
    for a, b in zip(ROAD, ROAD[1:]):                                  # the long way round
        m = c.line(a[0], a[1], b[0], b[1]); c.put(dilate(m), hexc('#0f1a26')); c.put(m | shift(m, 0, 1), hexc('#8a7a5e'))
    gx, gy = 70.0, 10.0
    gate = c.rect(65, 2, 75, 14); c.put(outline_mask(gate), K['ink']); c.put(gate, STONE[2]); c.put(c.rect(65, 2, 75, 3), STONE[3]); hole = c.rect(67, 6, 73, 14); c.put(hole, GOLD[0]); g.add(dilate(hole), LG['gold'], 0.7)
    cut = f >= 11
    if cut:                                                           # straight up
        u = min(1.0, (f - 10) / 4.0); fade = 1.0 if f < 20 else 1 - (f - 19) / 5.0
        m = c.line(6, 56, lerp(6, 70, u), lerp(56, 13, u)); c.put(dilate(m), GOLD[2], 0.8 * fade); c.put(m, GOLD[0], fade); g.add(dilate(m), LG['gold'], 0.9 * fade)
        px, py = lerp(6, 70, u), lerp(56, 13, u)
    else:
        px, py = road_at(ease_in_out(f / 11.0) * 0.55)
    if f < 20:
        for j in range(1, 4):
            if not cut:
                qx, qy = road_at(max(0.0, ease_in_out(max(0.0, f - j * 0.6) / 11.0) * 0.55)); m = c.disc(qx, qy, 1.3 - 0.3 * j); c.put(m, CYA[1], 0.7 - 0.18 * j)
        o = c.disc(px, py, 2.4); c.put(outline_mask(o), K['ink']); c.put(o, K['white']); g.add(dilate(dilate(o)), LG['gold'] if cut else L['cyan'], 1.0)
    flash_star(c, g, f, 10, 6, 55, 15, GOLD, LG['gold'], 1.6)
    burst(c, g, f, 14, gx, gy, GOLD, LG['gold'], 6521, arm=18, count=16, reach=15)
    for i in range(3):                                                # three crystals; the last one is kept
        x = 12 + i * 10.0
        saved = i == 2 and 14 <= f < 21
        yy = 12 - (4 * ease_out(min(1.0, (f - 13) / 4.0)) if saved else 0)
        mana_drop(c, g, x, yy, size=1.55, gain=1.7 if saved else 0.9)
        if saved:
            ring(c, g, x, yy, 6.5 + (f - 14) * 0.6, GOLD[0], LG['gold'], 1 - (f - 14) / 8.0, 0.8)
            cross = c.line(x - 4, yy + 11, x + 4, yy + 11) ; c.put(cross, GOLD[0]); g.add(cross, LG['gold'], 0.8)
    finish(c, g, t, 6525, GOLD[0], CYA[1], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Corazonada
CR_STOP = 12


def corazonada_frame(f):
    t = f / FRAMES
    c, g = blank()
    ballroom(c, g, t)
    pick = 58.0
    xs = (14.0, 28.7, 43.3, 58.0, 72.7)
    turned = 0.0 if f < CR_STOP + 1 else min(1.0, (f - CR_STOP) / 4.0) if f < 21 else max(0.0, 1 - (f - 20) / 4.0)
    rise = 7 * ease_out(turned)
    for x in xs:
        if x == pick:
            continue
        paint_card(c, g, x, 47, 1.0, size=1.42, glow=0.1)
    w = abs(math.cos(turned * math.pi)); y = 47 - rise
    if turned < 0.5:
        paint_card(c, g, pick, y, max(0.12, w), size=1.5, glow=0.4 + turned)
    else:                                                             # five stars
        hw = 6.8 * max(0.12, w); m = (np.abs(c.x - pick) <= hw) & (np.abs(c.y - y) <= 9.8); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[0]); inn = erode(m); c.put(inn, hexc('#8f2f63')); c.put(inn & (c.x < pick) & (c.y < y), hexc('#c04e86')); g.add(m, LG['gold'], 0.25); g.add(outline_mask(m), LG['gold'], 1.1)
        if w > 0.6:
            wish_star(c, g, pick, y - 1.5, 4.4, glow=0.6)
            for i in range(5):
                q = c.pixel(pick - 4 + i * 2, y + 6); c.put(q, GOLD[0]); g.add(q, LG['gold'], 0.8)
        th = np.arctan2(c.y - y, c.x - pick); rays = (((th / math.pi * 7 + t * 4) % 2) < 0.7) & ~dilate(m) & (np.hypot(c.x - pick, c.y - y) < 25); c.put(rays, GOLD[1], 0.35 * w); g.add(rays, LG['gold'], 0.35 * w)
    if f < CR_STOP:                                                   # a heart that knows
        a = (pick - 44) / 40.0 + math.cos(f / CR_STOP * 3 * math.pi) * 0.95 * (1 - f / CR_STOP) ** 0.7
    elif f < 20:
        a = (pick - 44) / 40.0
    else:
        a = lerp((pick - 44) / 40.0, (pick - 44) / 40.0 + 0.95, ease_in_out((f - 19) / 5.0))
    a = max(-1.1, min(1.1, a)); ln = 23.0 if turned < 0.3 else 23.0 - 7 * min(1.0, turned * 1.5)
    hx, hy = 44 + math.sin(a) * 34, 0 + math.cos(a) * ln
    chain = c.line(44, -4, hx, hy - 3); c.put(dilate(chain), K['ink'], 0.7); c.put(chain, GOLD[1]); c.put(chain & (((c.x + c.y) % 3) < 1), GOLD[0])
    beat = 1.0 + 0.16 * max(0.0, math.sin(t * 8 * math.pi))
    s = 1.45 * beat; dx, dy = (c.x - hx) / s, (c.y - hy) / s
    heart = (np.hypot(np.abs(dx) - 1.9, dy + 1.1) <= 2.3) | ((dy > -0.9) & (np.abs(dx) <= 4.0 - (dy + 0.9) * 0.92))
    c.put(outline_mask(heart), K['ink']); c.put(heart, hexc('#d63f7c')); c.put(heart & (dx < 0.4) & (dy < 0.6), hexc('#ff86b0')); c.put(c.disc(hx - 2.8, hy - 2.4, 1.0), K['white']); g.add(dilate(heart), LG['pink'], 0.7 * beat)
    if CR_STOP - 1 <= f < 20:
        ring(c, g, hx, hy, 6 + ((f - CR_STOP) % 4) * 2.6, LG and hexc('#ff86b0'), LG['pink'], 0.9 - 0.2 * ((f - CR_STOP) % 4), 0.7)
    burst(c, g, f, CR_STOP + 3, pick, 41, GOLD, LG['gold'], 6531, arm=22, count=20, reach=20)
    finish(c, g, t, 6535, hexc('#ff86b0'), GOLD[0], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Quemar las Naves
def ship(c, g, x, y, t, f, sail, s=1.0, ph=0.0):
    bob = math.sin(t * 2 * math.pi + ph) * 1.2; y = y + bob
    P = lambda pts: c.poly([(x + a * s, y + b * s) for a, b in pts])
    hull = P([(-15, 0), (15, 0), (18, -4), (12, 8), (-11, 8), (-17, -3)]); mast = c.rect(int(x) - 1, int(y - 27 * s), int(x), int(y))
    c.put(outline_mask(hull | mast), K['ink']); c.put(hull, hexc('#4a2a22')); c.put(hull & (c.y < y + 2), hexc('#8a5238')); c.put(hull & (np.abs(c.y - y - 4) < 0.6), hexc('#2a1512')); c.put(mast, hexc('#8a5238'))
    hw, hh = 9.0 * s, 9.0 * s; cy = y - 15 * s
    card = (np.abs(c.x - x) <= hw) & (np.abs(c.y - cy) <= hh); burn = np.sin(c.x * 0.9 + t * 4 * math.pi) * 1.6 + np.sin(c.x * 0.37 + 2) * 1.8
    left = card & (c.y < cy + hh * 0.35 + burn)                       # its sail is a card, eaten from below
    c.put(outline_mask(left), K['ink']); c.put(left, GOLD[1]); inn = erode(card) & left; c.put(inn, sail[1]); c.put(inn & (c.x < x), sail[0]); d = (np.abs(c.x - x) + np.abs(c.y - cy + 1.5 * s)) <= 3.4 * s; c.put(d & inn, K['white'])
    edge = left & ~shift(left, 0, -1); c.put(edge, KG['fire5']); c.put(shift(edge, 0, -1) & left, KG['fire3']); g.add(dilate(edge), LG['fire'], 1.0)
    for i in range(4):
        flame(c, g, x + (-10 + i * 6.5) * s, y - 1, (13 + (i % 2) * 6) * s, 4.4 * s, t, i * 0.29 + ph, gain=0.8)


def quemar_las_naves_frame(f):
    t = f / FRAMES
    c, g = blank()
    lake_night(c, g, t)
    for x in (18.0, 49.0):                                            # fire on the water
        m = (np.abs(c.x - x) < 13 + 3 * np.sin(c.y * 1.7 + t * 4 * math.pi)) & (c.y > 47) & (((c.y + f // 4) % 3) < 1); c.put(m, KG['fire2'], 0.6); g.add(m, LG['fire'], 0.35)
    ship(c, g, 51.0, 37.0, t, f, (BLUE[1], BLUE[2]), s=0.78, ph=2.0)
    ship(c, g, 19.0, 46.0, t, f, (KW['crim4'], KW['crim2']), s=1.05, ph=0.0)
    for i in range(22):                                               # the embers cross and become a ward
        u = (t * (1 + i % 2) + i * 0.217) % 1.0; x0, y0 = ((19, 22), (51, 22))[i % 2][0] + (i * 5 % 13) - 6, 28 - (i % 4) * 3
        px, py = lerp(x0, 78, u ** 1.6), y0 - math.sin(u * math.pi) * 14 + u * 8
        m = c.disc(px, py, 1.0 if i % 3 else 1.4); col = KG['fire5'] if u < 0.4 else KG['fire3'] if u < 0.7 else BLUE[1]; c.put(m, col); g.add(m, LG['fire'] if u < 0.7 else LB, 0.9)
    pul = 0.75 + 0.25 * math.sin(t * 4 * math.pi)
    ward_n(c, g, 77, 33, 9.5, a=pul)
    core = (np.abs(c.x - 77) + np.abs(c.y - 33)) <= 4; c.put(core, BLUE[1]); c.put(core & (c.x + c.y < 110), K['white']); g.add(core, LB, 0.9 * pul)
    for i in range(3):
        smoke(c, (f + i * 8) % FRAMES, 0, 24 + i * 17, 16, count=3, life=14, seed=6541 + i, spread=5, rise=1.4)
    finish(c, g, t, 6545, KG['fire3'], KG['fire5'], LG['fire'])
    return c, g


# ---------------------------------------------------------------------------------------- Mano Llena
def mano_llena_frame(f):
    t = f / FRAMES
    c, g = blank()
    gold_hall(c, g, t)
    kinds = [(KW['crim4'], KW['crim2']), (BLUE[1], BLUE[2]), (K['violet3'], K['violet1'])]
    fold = 0.0 if f < 20 else ease_in_out(min(1.0, (f - 19) / 3.0))
    x, y = 44.0, 74.0 + (0, 14, 32)[max(0, f - 21)]
    for i in range(10):
        a = f - 2 - i * 1.1
        if a < 0 and f < 20:
            continue
        k = ease_out(min(1.0, (a + 1) / 3.0)) if f < 20 else 1.0
        ang = (i - 4.5) * 0.198 * (1 - fold); R = lerp(20, 45, k) - 14 * fold
        cx, cy = x + math.sin(ang) * R, y - math.cos(ang) * R
        co, si = math.cos(ang), math.sin(ang); dx, dy = c.x - cx, c.y - cy; lx, ly = dx * co + dy * si, -dx * si + dy * co
        m = (np.abs(lx) <= 7) & (np.abs(ly) <= 10.5)
        c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); inn = (np.abs(lx) <= 5.8) & (np.abs(ly) <= 9.3); hi, lo = kinds[i % 3]; c.put(inn, lo); c.put(inn & (lx + ly < 0), hi); d = (np.abs(lx + 2.2) + np.abs(ly + 4)) <= 2.6; c.put(d & inn, K['white'])
        new = f < 20 and 0 <= a <= 3
        if new:
            g.add(m, LG['gold'], 0.5 - 0.1 * a); c.put(m, K['white'], 0.35 - 0.1 * a if a < 3 else 0.0)
        if f in (15, 16, 17):
            g.add(outline_mask(m), LG['gold'], 1.0); c.put(outline_mask(m) & (ly < -10), GOLD[0])
    if 14 <= f < 21:
        ring(c, g, x, y, 57 + (f - 14) * 3, GOLD[0], LG['gold'], 1 - (f - 14) / 7.0, 1.0)
    flash_star(c, g, f, 14, x, 17, 24, GOLD, LG['gold'], 1.8)
    sparks(c, g, f, 14, x, 26, 6551, 26, (1.0, 3.2), 7, GOLD, LG['gold'], gravity=0.12)
    finish(c, g, t, 6555, GOLD[0], CYA[1], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Reflejo Roto
RR_OUT = 8


def reflejo_roto_frame(f):
    t = f / FRAMES
    c, g = blank()
    mirror_hall(c, g, t)
    x, y = 44.0, 30.0
    fr = ((c.x - x) / 17.5) ** 2 + ((c.y - y) / 26.0) ** 2 <= 1; gl = ((c.x - x) / 14.5) ** 2 + ((c.y - y) / 23.0) ** 2 <= 1
    c.put(outline_mask(fr), K['ink']); c.put(fr, GOLD[2]); c.put(fr & ~shift(fr, 1, 1), GOLD[0]); c.put(gl, hexc('#1d3350')); band = gl & (((c.x + c.y * 0.6 + t * 44) % 44) < 7); c.put(band, hexc('#35608a'), 0.8); g.add(gl, L['cyan'], 0.07)
    foot = c.poly([(30, 60), (58, 60), (52, 56), (36, 56)]); c.put(outline_mask(foot), K['ink']); c.put(foot, GOLD[2])
    if RR_OUT - 5 <= f <= RR_OUT + 1:                                 # its image, inside
        type_card(c, g, x, y - 1, 'attack', alpha=0.65, glow=0.3, size=1.9); c.put(gl & (np.abs(c.x - x) < 9) & (np.abs(c.y - y) < 14), CYA[2], 0.25)
    hit = (44.0, 29.0)
    for i in range(8):                                                # the cracks
        a = i * math.pi / 4 + 0.35; x1, y1 = hit[0] + math.cos(a) * 9, hit[1] + math.sin(a) * 11; x2, y2 = x1 + math.cos(a + (0.5 if i % 2 else -0.4)) * 14, y1 + math.sin(a + (0.5 if i % 2 else -0.4)) * 15
        m = (c.line(*hit, x1, y1) | c.line(x1, y1, x2, y2)) & gl; k = 1.0 if RR_OUT - 1 <= f < 22 else 0.55; c.put(m, CYA[0], k); g.add(m, L['cyan'], 0.8 * k)
    bob = math.sin(t * 2 * math.pi) * 1.0
    type_card(c, g, 13, 34 + bob, 'attack', glow=0.3, size=1.9)
    age = f - RR_OUT
    if age >= 0:                                                      # and it steps out
        u = min(1.0, (age + 1) / 5.0); k = 1.0 if f < 20 else 1 - (f - 19) / 5.0
        px = lerp(48, 75, ease_out(u)); py = 34 + bob
        type_card(c, g, px, py, 'attack', alpha=0.8 * k, glow=0.8 * k, size=1.9)
        e = (np.abs(c.x - px) <= 9) & (np.abs(c.y - py) <= 13); c.put(e, CYA[1], 0.28 * k); rim = dilate(e) & ~e; c.put(rim, CYA[0], k); g.add(rim, L['cyan'], 1.1 * k)
        for pts in (((-9, -4), (-2, 1), (3, -13)), ((-2, 1), (2, 6), (9, 4)), ((2, 6), (-3, 13))):
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                m = c.line(px + ax, py + ay, px + bx, py + by) & e; c.put(m, K['white'], k); g.add(m, L['cyan'], 0.6 * k)
        for i in range(8):                                            # slivers fall off it
            a = i * 0.8; b = age * 0.9; sx, sy = 58 + math.cos(a) * (4 + b * 2.4), 30 + math.sin(a) * (6 + b * 1.6) + b * b * 0.35
            s = c.poly([(sx - 1.4, sy), (sx + 0.6, sy - 2), (sx + 1.3, sy + 1.4)]); c.put(s, CYA[0], max(0.0, 1 - age / 9.0)); g.add(s, L['cyan'], 0.6 * max(0.0, 1 - age / 9.0))
    burst(c, g, f, RR_OUT, 48, 30, CYA, L['cyan'], 6561, arm=20, count=18, reach=22, gravity=0.12)
    finish(c, g, t, 6565, CYA[1], K['violet3'], L['cyan'])
    return c, g


# ---------------------------------------------------------------------------------------- Décima Campanada
DC_TOLL = 12


def decima_campanada_frame(f):
    t = f / FRAMES
    c, g = blank()
    belfry(c, g, t)
    x, y = 44.0, 9.0
    age = f - DC_TOLL
    if age < 0:
        sway = math.sin(f / 4.0 * 2 * math.pi) * (0.04 + 0.012 * f)
    else:
        sway = math.cos(age / 6.0 * math.pi) * -0.42 * math.exp(-age * 0.14)
    foes = ((15.0, 44.0), (73.0, 44.0))
    for i, (sx, sy) in enumerate(foes):
        h = age - 2
        foe_sigil(c, g, sx + ((2, -2, 1)[h] if 0 <= h <= 2 else 0), sy, t, r=7.5, hit=h if 0 <= h <= 9 else -99)
    if 0 <= age <= 9:
        for j in range(4):
            r = 8 + (age - j * 0.9) * 8.5
            if r > 8:
                ring(c, g, x, 30, r, GOLD[0] if j == 0 else GOLD[1], LG['gold'], max(0.0, 1 - age / 9.0) * (1 - 0.2 * j), 1.3 - 0.2 * j, 0.85)
    co, si = math.cos(sway), math.sin(sway)
    dx, dy = c.x - x, c.y - y; lx, ly = dx * co + dy * si, -dx * si + dy * co
    prof = np.where(ly < 5, 5 + ly * 0.9, np.where(ly < 24, 9.0 + (np.clip(ly - 5, 0, None) / 19.0) ** 2.2 * 5.5, 15.5))
    bell = (ly >= 0) & (ly <= 28) & (np.abs(lx) <= prof)
    clap = np.hypot(lx + (3.5 if sway > 0 else -3.5) * (1 if age >= 0 else 0.3), ly - 30) <= 3.2
    yoke = (np.abs(lx) <= 9) & (ly >= -4) & (ly <= 0)
    c.put(outline_mask(clap), K['ink']); c.put(clap, STONE[2]); c.put(outline_mask(bell | yoke), K['ink']); c.put(yoke, hexc('#6a3f26'))
    c.put(bell, DOWN); c.put(bell & (lx < -1), GOLD[1]); c.put(bell & (np.abs(lx + prof * 0.55) < 1.4), GOLD[0]); c.put(bell & (lx > prof * 0.55), GOLD[2]); c.put(bell & (np.abs(ly - 24) < 0.7), hexc('#5a3a12')); c.put(bell & (np.abs(ly - 7) < 0.7), hexc('#5a3a12')); g.add(bell, LG['gold'], 0.10 + (0.55 * max(0.0, 1 - age / 7.0) if age >= 0 else 0.02 * f))
    rune = (np.abs(lx) + np.abs(ly - 15) <= 4) & ~(np.abs(lx) + np.abs(ly - 15) <= 2); c.put(rune, K['white'] if age >= 0 and f < 21 else hexc('#5a3a12')); g.add(rune, LG['gold'], 1.0 if 0 <= age < 9 else 0.0)
    n = min(10, f - 1) if f < 21 else 0                               # the ten strokes
    for i in range(10):
        a = math.pi * (0.08 + 0.84 * i / 9.0); px, py = x - math.cos(a) * 35, 60 - math.sin(a) * 5
        on = i < n; m = c.disc(px, py, 1.9 if i < 9 else 2.6); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[0] if on else hexc('#2c2747')); g.add(m, LG['gold'], 1.0 if on else 0.0)
        if on and i == n - 1 and f < 12:
            ring(c, g, px, py, 4, GOLD[0], LG['gold'], 0.8, 0.6)
    for i, (sx, sy) in enumerate(foes):
        burst(c, g, f, DC_TOLL + 2, sx, sy, GOLD, LG['gold'], 6571 + i, arm=20, count=18, reach=18)
    flash_star(c, g, f, DC_TOLL, x, 28, 32, GOLD, LG['gold'], 2.0)
    finish(c, g, t, 6575, GOLD[0], K['violet3'], LG['gold'])
    if age in (0, 1, 2):
        shake(c, g, (1, -1, 1)[age], 0)
    return c, g


# ---------------------------------------------------------------------------------------- Primer Deseo
PD_IN, PD_UP = 6, 9


def primer_deseo_frame(f):
    t = f / FRAMES
    c, g = blank()
    wishing_plaza(c, g, t)
    wx, wy = 44.0, float(CA_WELL[1])
    vc, vg = blank(); well(vc, vg, t, splash=0)                       # the well of the plaza, brought to the middle
    dx = int(wx - CA_WELL[0]); src = np.roll(vc.px, dx, axis=1); m = src[..., 3] > 0
    c.px[m] = src[m]
    on = f >= 16 and f < 22
    wishes(c, g, 1 if on else 0, f, 16)
    if f <= PD_IN:                                                    # one coin
        u = f / float(PD_IN); px, py = lerp(wx - 26, wx - 3, u), lerp(40, wy - 1, u) - math.sin(u * math.pi) * 14
        w = max(0.7, 3.4 * abs(math.cos(f * 1.3))); m = ((c.x - px) / w) ** 2 + ((c.y - py) / 3.4) ** 2 <= 1; c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); c.put(m & (c.y < py), GOLD[0]); g.add(m, LG['gold'], 0.7)
    if f >= PD_IN and f < 21:                                         # and the well answers
        k = min(1.0, (f - PD_IN + 1) / 4.0) if f < 17 else 1 - (f - 16) / 5.0
        sh = c.poly([(wx - 8, wy - 1), (wx + 8, wy - 1), (wx + 15, 8), (wx - 15, 8)]); c.put(sh & (((c.x + c.y) % 2) < 1), GOLD[0], 0.32 * k); g.add(sh, LG['gold'], 0.22 * k)
        lip = (np.abs(c.x - wx) <= 9) & (np.abs(c.y - wy) <= 1); c.put(lip, GOLD[0], k); g.add(dilate(lip), LG['gold'], k)
    sparks(c, g, f, PD_IN, wx, wy - 1, 6581, 18, (0.8, 2.6), 7, GOLD, LG['gold'], gravity=0.16)
    if PD_UP <= f < 16:                                               # with a star
        u = (f - PD_UP) / 7.0; px, py = lerp(wx, 31, ease_in_out(u)), lerp(wy - 3, 8, ease_out(u))
        wish_star(c, g, px, py, 8.5 - 3.9 * u, turn=u * 2 * math.pi, glow=1.1)
        for j in range(1, 6):
            v = max(0.0, u - j * 0.06); m = c.disc(lerp(wx, 31, ease_in_out(v)), lerp(wy - 3, 8, ease_out(v)) + 3, 1.3 - 0.2 * j); c.put(m, GOLD[0], 0.9 - 0.15 * j); g.add(m, LG['gold'], 0.7)
    flash_star(c, g, f, PD_UP, wx, wy - 3, 18, GOLD, LG['gold'], 1.7)
    finish(c, g, t, 6585, GOLD[0], CYA[1], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Segundo Deseo
SD_LAND = 8


def segundo_deseo_frame(f):
    t = f / FRAMES
    c, g = blank()
    standing_stones(c, g, t)
    x, base = 44.0, 56.0
    age = f - SD_LAND
    k = 0.0 if age < 0 else ease_out(min(1.0, (age + 1) / 4.0)) if f < 20 else 1 - ease_in_out((f - 19) / 5.0)
    wishes(c, g, 2 if 0 <= age and f < 22 else 1, f, SD_LAND)
    ped = c.rect(39, 51, 49, 56); c.put(outline_mask(ped), K['ink']); c.put(ped, STONE[2]); c.put(c.rect(39, 51, 49, 51), STONE[3])
    flame(c, g, x, 51, 11 + 3 * k, 4.6, t, 0.2, gain=1.0)             # the little flame it keeps
    if k > 0:
        dome(c, g, x, base, 27 * k, 33 * k, t, a=0.55 + 0.45 * k)
        for r, a in ((28.5, 0.7), (31, 0.35)):
            m = (np.abs(np.hypot((c.x - x) / r, (c.y - base) / (r * 1.2)) - 1) * r < 0.7) & (c.y < base); c.put(m, GOLD[0], a * k); g.add(m, LG['gold'], a * k)
    if age < 0:                                                       # it comes down
        u = ease_in_out(f / float(SD_LAND)); px, py = 44 + math.sin(u * math.pi) * 16, lerp(6, 40, u)
        wish_star(c, g, px, py, 4.6 + 4.5 * u, turn=u * 2 * math.pi, glow=1.1)
        for j in range(1, 6):
            v = max(0.0, u - j * 0.07); m = c.disc(44 + math.sin(v * math.pi) * 16, lerp(6, 40, v), 1.6 - 0.25 * j); c.put(m, GOLD[1], 0.8 - 0.13 * j); g.add(m, LG['gold'], 0.6)
    for i, (sx, d) in enumerate(((7.0, 1), (81.0, -1))):              # and blows break on it
        for b in (12 + i * 2, 17 + i):
            a = f - b
            if -3 <= a <= 0:
                px = lerp(sx, x - d * 27, (a + 3) / 3.0); m = c.line(px - d * 7, 34 + i * 6, px, 36 + i * 4); c.put(dilate(m), KW['crim2']); c.put(m, KW['crim5']); g.add(m, LW['crimson'], 1.0)
            flash_star(c, g, f, b, x - d * 26, 36 + i * 4, 10, BLUE, LB, 1.4)
            sparks(c, g, f, b, x - d * 26, 36 + i * 4, 6591 + b, 8, (0.7, 1.8), 5, BLUE, LB, gravity=0.1)
    burst(c, g, f, SD_LAND, x, 40, GOLD, LG['gold'], 6595, arm=24, count=22, reach=28)
    finish(c, g, t, 6597, GOLD[0], BLUE[1], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Último Deseo
UD_JOIN, UD_FALL = 5, 11


def ultimo_deseo_frame(f):
    t = f / FRAMES
    c, g = blank()
    nebula(c, g, t)
    x, top = 44.0, 15.0; age = f - UD_FALL
    foes = ((15.0, 47.0), (44.0, 51.0), (73.0, 47.0))
    for i, (sx, sy) in enumerate(foes):
        foe_sigil(c, g, sx + ((2, -2, 1)[age - 1] if 1 <= age <= 3 else 0), sy, t, r=7.0, hit=age - 1 if 1 <= age <= 10 else -99)
    th, q = np.arctan2(c.y - top, c.x - x), np.hypot(c.x - x, c.y - top)
    if f < UD_JOIN or f >= 21:                                        # three stars…
        u = 0.0 if f >= 21 or f == 0 else f / float(UD_JOIN)
        for i in range(3):
            a = -math.pi / 2 + i * 2 * math.pi / 3 + t * 2 * math.pi; r = 24 * (1 - ease_in_out(u)); s = 1.0 if f < 21 else (f - 20) / 4.0
            wish_star(c, g, x + math.cos(a) * r, top + 6 + math.sin(a) * r * 0.5, 6.2 * s, turn=a, glow=0.8)
    else:                                                             # …and one wish
        k = min(1.0, (f - UD_JOIN + 1) / 3.0) if f < 17 else max(0.0, 1 - (f - 16) / 5.0)
        rays = (((th / math.pi * 8 + t * 4) % 2) < 0.75) & (q < 40 * k); c.put(rays, GOLD[1], 0.35 * k); g.add(rays, LG['gold'], 0.35 * k)
        if k > 0.05:
            wish_star(c, g, x, top + 1, 14.5 * k, turn=math.sin(t * 4 * math.pi) * 0.08, glow=1.0)
    if 0 <= age <= 7:                                                 # the sky comes down on all of them
        k = 1 - age / 8.0
        for i, (sx, sy) in enumerate(foes):
            w = (3, 6.5, 6, 5, 3.6, 2.4, 1.3, 0.6)[age]
            cx = lerp(x, sx, np.clip((c.y - top) / (sy - top), 0, 1)); m = (np.abs(c.x - cx) <= w * np.clip(0.35 + (c.y - top) / 40.0, 0, 1)) & (c.y > top) & (c.y < sy + 2)
            c.put(m, GOLD[1], 0.85 * k); core = (np.abs(c.x - cx) <= w * 0.4) & m; c.put(core, K['white'], k); g.add(m, LG['gold'], 0.9 * k)
            ring(c, g, sx, sy + 3, 5 + age * 3.2, GOLD[0], LG['gold'], k, 1.0, 0.4)
    for i, (sx, sy) in enumerate(foes):
        burst(c, g, f, UD_FALL + 1, sx, sy, GOLD, LG['gold'], 6601 + i, arm=18, count=18, reach=16, gravity=0.12)
    flash_star(c, g, f, UD_JOIN, x, top + 1, 30, GOLD, LG['gold'], 2.0)
    finish(c, g, t, 6605, GOLD[0], K['violet3'], LG['gold'])
    if age in (1, 2):
        shake(c, g, 0, 1 if age == 1 else -1)
    return c, g


# ---------------------------------------------------------------------------------------- Esperar al Alba
def esperar_al_alba_frame(f):
    t = f / FRAMES
    c, g = blank()
    step = min(5, f // 3) if f < 21 else max(0, int(5 - (f - 20) * 1.25))
    k = min(1.0, max(0.0, f / 15.0)) if f < 20 else 1 - (f - 19) / 5.0
    night = (hexc('#0b0d22'), hexc('#1a1738'), hexc('#2b1f4a')); dawn = (hexc('#3b3a7a'), hexc('#a34f7e'), hexc('#f0935a'))
    bay = ((c.x.astype(int) % 2) * 2 + (c.y.astype(int) % 2) * 1) / 4.0
    for i in range(3):                                                # the sky, band by band
        m = (c.y + bay * 9 >= i * 16) & (c.y < 50); c.put(m, tuple(lerp(np.array(night[i]), np.array(dawn[i]), k)))
    twinkling_stars(c, g, t, 6611, max(0, int(18 * (1 - k))), (2, 2, 86, 30))
    sy = lerp(62, 34, ease_in_out(max(0.0, (k - 0.35) / 0.65)))
    if k > 0.35:
        th, q = np.arctan2(c.y - sy, c.x - 44), np.hypot(c.x - 44, c.y - sy)
        rays = (((th / math.pi * 12 + t * 2) % 2) < 0.8) & (q < 60) & (c.y < 50); c.put(rays, hexc('#ffd98a'), 0.30 * (k - 0.35) / 0.65); g.add(rays & (q < 40), LG['gold'], 0.22 * k)
        sun = (q <= 12) & (c.y < 50); c.put(dilate(dilate(sun)) & (c.y < 50), hexc('#ffb45e')); c.put(sun, hexc('#ffe9a8')); c.put((q <= 8) & (c.y < 50), K['white']); g.add(sun, LG['gold'], 0.6)
    hills = c.y > 46 + 3 * np.sin(c.x * 0.09 + 1) ; c.put(hills, tuple(lerp(np.array(hexc('#0d0b1c')), np.array(hexc('#3a2140')), k))); c.put(hills & ~shift(hills, 0, 1), tuple(lerp(np.array(hexc('#262048')), np.array(hexc('#ffb45e')), k)))
    for i, (sx, sy_) in enumerate(((15.0, 34.0), (73.0, 34.0))):      # what waited in the dark fades with it
        a = 1.0 if k < 0.6 else max(0.0, 1 - (k - 0.6) / 0.35)
        if a > 0:
            foe_sigil(c, g, sx, sy_, t, r=7.5, a=a * 0.9)
        if f in range(13, 19):
            sparks(c, g, f, 13, sx, sy_, 6613 + i, 14, (0.5, 1.7), 6, GOLD, LG['gold'], gravity=-0.05)
    for i in range(5):                                                # five candles, five turns
        x = 20 + i * 12.0; lit = i >= step
        h = 8 if lit else 5; wax = c.rect(int(x) - 2, 58 - h, int(x) + 1, 58); c.put(outline_mask(wax), K['ink']); c.put(wax, hexc('#e8dcc0')); c.put(wax & (c.x > x - 0.5), hexc('#a8987e'))
        if lit:
            flame(c, g, x - 0.5, 58 - h, 8.5, 3.0, t, i * 0.31, gain=0.9)
        else:
            smoke(c, f, 3 * (i + 1), x, 50, count=3, life=7, seed=6620 + i, spread=1.6, rise=1.5, big=0.7)
    burst(c, g, f, 15, 44, 34, GOLD, LG['gold'], 6627, arm=30, count=20, reach=34, gravity=0.0)
    finish(c, g, t, 6629, GOLD[0], hexc('#ffb45e'), LG['gold'], dark=0.4)
    return c, g


# ---------------------------------------------------------------------------------------- Los Cinco Sellos
SEALS = ((44.0, 9.0), (25.0, 23.0), (63.0, 23.0), (30.0, 46.0), (58.0, 46.0))


def seal(c, g, x, y, r, kind, lit, t, flash=0.0):
    """A disc of stone with one of five runes cut in it."""
    q = np.hypot(c.x - x, c.y - y); m = q <= r
    c.put(outline_mask(m), K['ink']); c.put(m, STONE[2] if lit < 0.5 else hexc('#4a3a22')); c.put(m & ~shift(m, 1, 1), STONE[3] if lit < 0.5 else GOLD[0]); c.put(m & (np.abs(q - r * 0.78) < 0.55), STONE[0] if lit < 0.5 else GOLD[1])
    dx, dy = (c.x - x) / (r * 0.5), (c.y - y) / (r * 0.5); w = 0.30 if r > 8 else 0.42
    if kind == 0:
        s = (np.abs(np.abs(dx) + np.abs(dy) - 0.9) < w) | (np.hypot(dx, dy) < 0.25)
    elif kind == 1:
        s = ((np.abs(dx) < w * 0.8) & (np.abs(dy) < 1.1)) | ((np.abs(dy + 0.3) < w * 0.8) & (np.abs(dx) < 0.95))
    elif kind == 2:
        s = (np.abs(np.hypot(dx, dy) - 0.8) < w * 0.9) | ((np.abs(dx) < w * 0.7) & (np.abs(dy) < 1.15))
    elif kind == 3:
        s = (np.abs(dy - np.abs(dx) * 1.1 + 0.65) < w * 1.1) & (np.abs(dx) < 1.05) | ((np.abs(dy - 0.95) < w * 0.7) & (np.abs(dx) < 0.95))
    else:
        s = (np.abs(dx - dy) < w * 1.2) & (np.abs(dx) < 0.95) | (np.abs(dx + dy) < w * 1.2) & (np.abs(dx) < 0.95)
    s &= m; c.put(s, STONE[0] if lit < 0.5 else K['white']); g.add(s, LG['gold'], 1.1 * lit); g.add(m, LG['gold'], 0.15 * lit + flash)
    return m


def los_cinco_sellos_frame(f):
    t = f / FRAMES
    c, g = blank()
    fortune_temple(c, g, t)
    o = 0.0 if f < 14 else ease_out(min(1.0, (f - 13) / 4.0)) if f < 20 else 1 - ease_in_out((f - 19) / 5.0)
    n = min(5, f // 2) if f < 21 else 0
    arch = ((c.x >= 12) & (c.x <= 76) & (c.y >= 24) & (c.y <= 60)) | (((c.x - 44) / 32.0) ** 2 + ((c.y - 24) / 24.0) ** 2 <= 1) & (c.y <= 24)
    c.put(outline_mask(arch), K['ink']); c.put(arch, STONE[2]); inner = erode(erode(erode(arch))) & (c.y < 60); c.put(arch & ~shift(arch, 1, 1), STONE[3]); c.put(inner, K['ink'])
    if o > 0:                                                         # behind it, the way out
        w = 28 * o; light = inner & (np.abs(c.x - 44) <= w); c.put(light, GOLD[0]); c.put(light & (np.abs(c.x - 44) <= w * 0.65), K['white']); g.add(light, LG['gold'], 0.45 * o)
        th = np.arctan2(c.y - 32, c.x - 44); rays = (((th / math.pi * 10 + t * 2) % 2) < 0.8) & ~inner; c.put(rays, GOLD[1], 0.35 * o); g.add(rays, LG['gold'], 0.30 * o)
    for s in (-1, 1):                                                 # two leaves of stone
        off = 26 * o; leaf = inner & ((c.x - 44) * s >= off) ; c.put(leaf, STONE[1]); c.put(leaf & (((c.y - 4) % 9) < 1), STONE[0]); c.put(leaf & ((c.x - 44) * s < off + 1), STONE[3] if o == 0 else GOLD[0]); c.put(leaf & (((c.x + c.y * 3) % 29) < 1), STONE[2])
    order = (1, 3, 0, 4, 2)
    for i, (sx, sy) in enumerate(SEALS):
        rank = order.index(i); lit = 1.0 if rank < n else 0.0
        dx = 0 if i == 0 else (-1 if sx < 44 else 1) * 26 * o * 0.55
        if i == 0 and o > 0:
            k = 1 - o; dy = -8 * o
        else:
            k, dy = 1.0, 0.0
        if k > 0.3:
            seal(c, g, sx + dx, sy + 5 + dy, 6.8, i, lit, t, flash=0.7 if f == rank * 2 + 2 else 0.0)
        burst(c, g, f, rank * 2 + 2, sx, sy + 5, GOLD, LG['gold'], 6631 + i, arm=13, count=9, reach=9)
    if n >= 2 and o < 0.5:                                            # the light runs from one to the next
        for a, b in zip(order[:n], order[1:n]):
            m = c.line(SEALS[a][0], SEALS[a][1] + 5, SEALS[b][0], SEALS[b][1] + 5); far = np.ones_like(m)
            for q in (a, b):
                far &= np.hypot(c.x - SEALS[q][0], c.y - SEALS[q][1] - 5) > 7.6
            c.put(m & far, GOLD[0]); g.add(m & far, LG['gold'], 0.9)
    burst(c, g, f, 14, 44, 32, GOLD, LG['gold'], 6637, arm=34, count=34, reach=40, gravity=0.04)
    finish(c, g, t, 6639, GOLD[0], K['white'], LG['gold'])
    if f in (13, 14):
        shake(c, g, 1 if f == 13 else -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Sello
def sello_frame(f):
    t = f / FRAMES
    c, g = blank()
    arcane_chamber(c, g, t)
    x, y = 44.0, 29.0 + math.sin(t * 2 * math.pi) * 1.2
    a = f % 12; pulse = max(0.0, 1 - a / 6.0)
    th, q = np.arctan2(c.y - y, c.x - x), np.hypot(c.x - x, c.y - y)
    band = (np.abs(q - 23) < 0.7) & (((th / (2 * math.pi) * 10 + t * 2) % 1) < 0.62); c.put(band, GOLD[1], 0.9); g.add(band, LG['gold'], 0.5)
    ward_n(c, g, x, y, 21 + 1.5 * pulse, a=0.55 + 0.45 * pulse)       # the block it brings
    seal(c, g, x, y, 14.5, 0, 1.0, t, flash=0.35 * pulse)
    for i in range(12):
        an = i * math.pi / 6; m = c.disc(x + math.cos(an) * 12.9, y + math.sin(an) * 12.9, 0.7); c.put(m, GOLD[2])
    shine = (np.abs((c.x - x) + (c.y - y) - (t * 90 - 45)) < 2) & (q < 14); c.put(shine, K['white'], 0.5)
    if a <= 6:
        ring(c, g, x, y, 15 + a * 3, GOLD[0], LG['gold'], 1 - a / 7.0, 0.8)
    for i in range(5):                                                # one of five
        px = 20 + i * 12.0; on = i == 0 or (i <= (f // 12) + 1)
        m = c.disc(px, 57, 3.0); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1] if on else STONE[1]); c.put(m & (c.y < 56.5) & (c.x < px + 0.5), GOLD[0] if on else STONE[1]); g.add(m, LG['gold'], 0.6 if on else 0.0)
    flash_star(c, g, f, 0, x, y, 20, GOLD, LG['gold'], 1.4); flash_star(c, g, f, 12, x, y, 20, GOLD, LG['gold'], 1.4)
    finish(c, g, t, 6645, GOLD[0], BLUE[1], LG['gold'])
    return c, g


ILLUSTRATIONS = {
    'carrerilla': carrerilla_frame, 'puno_cerrado': puno_cerrado_frame, 'atajo': atajo_frame, 'corazonada': corazonada_frame, 'quemar_las_naves': quemar_las_naves_frame,
    'mano_llena': mano_llena_frame, 'reflejo_roto': reflejo_roto_frame, 'decima_campanada': decima_campanada_frame, 'primer_deseo': primer_deseo_frame,
    'esperar_al_alba': esperar_al_alba_frame, 'los_cinco_sellos': los_cinco_sellos_frame, 'segundo_deseo': segundo_deseo_frame, 'ultimo_deseo': ultimo_deseo_frame, 'sello': sello_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
