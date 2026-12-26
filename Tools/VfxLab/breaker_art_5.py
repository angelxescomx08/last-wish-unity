"""Animated pixel-art illustrations for the second lot of cards made to break the game (Domain BreakerContent; 88x64, 24 frames at 12 fps, seamless loop), fifth part:
what is burnt, the relics, the army, the Carga and the Heridas.
  pira                 Pira (cada carta agotada, +1 Multi): cards fall on a pyre and each one makes its flames higher; an × stands in them.
  dia_de_muertos       Día de Muertos (tus cartas agotadas vuelven): marigolds, candles, and the burnt cards coming up out of the ash.
  vitrina              Vitrina (3 por reliquia): a cabinet of relics; each one gives a ray and all of them leave together.
  altar_de_reliquias   Altar de Reliquias (sacrifica una; otra se vuelve dorada): one relic crumbles on the left of the altar and the one on the right turns gold.
  reliquia_prestada    Reliquia Prestada (una Legendaria hasta que acabe el combate): a crown under glass; the glass lifts, and a label with a clock hangs from it.
  leva_forzosa         Leva Forzosa (duplica tus Soldados): a horn sounds; behind each soldier stands another.
  ceremonia_de_ascenso Ceremonia de Ascenso (4 Soldados, 1 Capitán): four lights leave the ranks and a taller one kneels up in gold.
  todos_a_una          Todos a Una (cada Soldado golpea tantas veces como seáis): every spear at the same sigil, at once.
  resorte              Resorte (tu Carga crece la mitad): a spring is pressed and the ball of Carga over it swells.
  rompemontanas        Rompemontañas (Fuerza por Carga): a fist of light goes into a mountain and it opens in two.
  corona_de_heridas    Corona de Heridas (+1 Multi por Herida): cards with a gash turn in a ring and become a crown over the ×.
  todo_el_arsenal      Todo el Arsenal (un golpe con cada Arma): lance, axe, flail and scythe fall one after another on the same sigil.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, flame
from warrior_art import shake, rising_chevrons, dust_puffs
from rogue_pool_art_3 import slash_line
from warrior_pool_art import foe_sigil, life_heart, sword, shield, armory, candle, KW, LW
from warrior_pool_art_2 import war_horn, sound_rings, graveyard, arena_night, rampart_night, crimson_dusk, helm
from warrior_pool_art_3 import order_hall, red_chapel, ruined_court, night_dunes
from warrior_pool_art_4 import great_plain, mountain_top, siege_night
from mage_pool_art import KG, LG, lerp, smoke, arcane_hall, candle_crypt
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB, CRIM_PAL, GOLD_PAL
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from combo_art_2 import FIRE
from strategy_art import clock
from strategy_art_3 import lance, headsman, flail, reaper, wound
from strategy_art_4 import charge, soldado
from strategy_art_5 import card
from breaker_art import HOT, box, times, number, multi, pop_of, grow, night
from breaker_art_2 import gold_star, star5


def relic(c, g, x, y, kind, s=1.0, cols=None, a=1.0, lit=0.4):
    """A small relic: 0 an urn, 1 a ring, 2 a crown, 3 an eye, 4 a tooth, 5 a book."""
    pal = cols or ((hexc('#f0b0a0'), hexc('#b8503c'), hexc('#6a2418')), (hexc('#fff0c0'), hexc('#d9a24a'), hexc('#7a5426')), (hexc('#ffe9a8'), hexc('#e0a83a'), hexc('#8a5a1e')), (hexc('#e8e0ff'), hexc('#8a6ad0'), hexc('#3a2470')), (hexc('#fffaf0'), hexc('#d8c8a4'), hexc('#8a7454')), (hexc('#a8e0c0'), hexc('#3a8a68'), hexc('#1a4a3a')))[kind]; lx, ly = (c.x - x) / s, (c.y - y) / s; hole = np.zeros((AH, AW), bool)
    if kind == 0:
        m = (np.hypot(lx / 5.0, (ly - 1) / 5.0) <= 1) | ((np.abs(lx) <= 2.2) & (ly > -7) & (ly < 0)) | ((np.abs(lx) <= 3.6) & (np.abs(ly + 6.6) < 1)) | ((np.abs(lx) <= 3) & (ly > 4) & (ly < 7))
    elif kind == 1:
        r = np.hypot(lx, ly - 1.5); m = (r <= 5.4) & (r >= 3.0) | (np.abs(lx) + np.abs(ly + 5) <= 3.2); hole = np.abs(lx) + np.abs(ly + 5) <= 2.0
    elif kind == 2:
        m = c.poly([(x + px * s, y + py * s) for px, py in ((-6.5, 5), (-7, -4), (-3.4, 0), (0, -6.5), (3.4, 0), (7, -4), (6.5, 5))]); hole = np.hypot(lx, ly - 2.6) <= 1.3
    elif kind == 3:
        m = (np.hypot(lx / 6.4, ly / 5.8) <= 1); hole = np.hypot(lx, ly) <= 2.6
    elif kind == 4:
        m = c.poly([(x + px * s, y + py * s) for px, py in ((-4.5, -6), (4, -6), (5, -2), (2, 3), (0, 8), (-1.5, 3), (-5, -2))])
    else:
        m = (np.abs(lx) <= 5) & (np.abs(ly) <= 6.4); hole = np.abs(lx) + np.abs(ly) <= 2.2
    c.put(outline_mask(m), K['ink'], a); c.put(m, pal[1], a); c.put(m & ~shift(m, -1, -1), pal[2], a); c.put(m & ~shift(m, 1, 1), pal[0], a); c.put(hole, KG['crim4'] if kind in (2, 5) else CYA[1] if kind == 1 else K['ink'], a); g.add(m, LG['gold'], 0.3 * lit * a); g.add(hole, LG['gold'], 0.7 * lit * a); return m


# ---------------------------------------------------------------------------------------- Pira
def pira_frame(f):
    t = f / FRAMES; c, g = blank(); graveyard(c, g, t); falls = (3, 8, 13, 18); n = sum(f >= h for h in falls); k = (0.55 + 0.17 * n) if f < 22 else lerp(1.23, 0.55, (f - 21) / 3.0); x, base = 44.0, 56.0
    for i in range(4):                                                 # logs
        l = dilate(c.line(x - 18 + i * 3, base + 3 - i % 2 * 3, x + 18 - (3 - i) * 3, base - 2 + i % 2 * 4)); c.put(outline_mask(l), K['ink']); c.put(l, hexc('#5a3420')); c.put(l & ~shift(l, 0, 1), hexc('#8a5636'))
    kinds = ('attack', 'skill', 'power', 'attack')
    for i, h in enumerate(falls):
        a = f - h
        if -4 <= a < 0:
            u = (a + 5) / 5.0; card(c, g, lerp(16 + i * 18, x - 6 + i * 4, u), lerp(-12, 44, u * u), kinds[i], 1.1, ang=(i - 1.5) * 0.3 * u + 0.2, f=f)
        elif 0 <= a <= 4:
            keep = c.y < 50 - a * 7; card(c, g, x - 6 + i * 4, 45, kinds[i], 1.1, ang=(i - 1.5) * 0.3, a=1 - a / 5.0, frame=FIRE[1], keep=keep, f=f)
    pp = max(pop_of(f, h) for h in falls)
    for i in range(7):
        flame(c, g, x - 15 + i * 5, base + 2, (15 + 9 * math.sin(i * math.pi / 6.0)) * k * (1 + 0.3 * pp) + 2 * math.sin(i * 2.1 + t * 4 * math.pi), 5.5 + 1.5 * k, t, i * 0.17, gain=0.8)
    for i, h in enumerate(falls):
        sparks(c, g, f, h, x, 40, 9800 + i, 14, (0.8, 2.4), 8, FIRE, LG['ember'], gravity=-0.03)
    times(c, g, x, 49 - 9 * k, 0.8 + 0.42 * k + 0.35 * pp, 0.7 + pp); number(c, g, '+1', 74, 14, 2, 0.6, None, min(1.0, pp * 2)) if pp > 0 else None; finish(c, g, t, 9805, FIRE[0], VIO[1], LG['ember']); return c, g


# ---------------------------------------------------------------------------------------- Día de Muertos
def marigold(c, g, x, y, r, seed=0):
    m = np.zeros((AH, AW), bool)
    for k in range(7):
        an = k * 2 * math.pi / 7 + seed; m |= c.disc(x + math.cos(an) * r * 0.6, y + math.sin(an) * r * 0.6, r * 0.48)
    c.put(outline_mask(m), hexc('#6a2408')); c.put(m, hexc('#f08a1e')); c.put(m & ~shift(m, 1, 1), hexc('#ffc24a')); c.put(c.disc(x, y, r * 0.42), hexc('#c84a10')); g.add(m, LG['gold'], 0.18)


def dia_de_muertos_frame(f):
    t = f / FRAMES; c, g = blank(); candle_crypt(c, g, t); up = 7
    ar = np.abs(np.hypot((c.x - 44) / 1.35, c.y - 50) - 31) <= 2.0; ar &= c.y < 50
    for k in range(15):                                                # an arch of marigolds
        an = math.pi + k * math.pi / 14; marigold(c, g, 44 + math.cos(an) * 40, 50 + math.sin(an) * 40 + 2 * abs(k - 7) * 0.3, 4.4, k)
    for i in range(5):
        b = up + abs(i - 2); a = f - b; x = 44 + (i - 2) * 14.5; y0 = 45 + abs(i - 2) * 2.5; u = 0.0 if a < 0 else min(1.08, grow(a, 5)) if f < 21 else 1.0; al = 1.0 if f < 21 else (24 - f) / 3.0; y = lerp(72, y0, u) + (0.9 * math.sin(t * 4 * math.pi + i) if a > 5 else 0)
        if a >= 0:
            card(c, g, x, y, ('skill', 'attack', 'power', 'attack', 'skill')[i], 1.35, ang=(i - 2) * 0.13, a=al, lit=0.5 + pop_of(f, b), frame=hexc('#ffb040'), f=f); ring(c, g, x, y, 13 + a, hexc('#ffb040'), LG['gold'], 1 - a / 7.0) if a < 7 else None
            sparks(c, g, f, b, x, 60, 9810 + i, 9, (1.0, 2.6), 7, WARM, LG['gold'], gravity=0.06, spread=(math.pi * 1.2, math.pi * 1.8))
    sx, sy = 44.0, 20.0; m = c.disc(sx, sy, 9) | box(c, sx - 5, sy + 6, sx + 5, sy + 12); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#fff6e8')); c.put(m & ~shift(m, -1, -1), hexc('#d8c8c0')); gl = 0.7 + 0.5 * pop_of(f, up, 8)
    for sg in (-1, 1):                                                 # a sugar skull, smiling
        e = c.disc(sx + sg * 4, sy - 0.5, 2.8); c.put(e, hexc('#1f8ac8') if sg < 0 else hexc('#c8408a')); e2 = c.disc(sx + sg * 4, sy - 0.5, 1.6); c.put(e2, HOT[1]); g.add(e2, LG['gold'], 1.2 * gl); c.put(c.pixel(sx + sg * 7, sy + 5) | c.pixel(sx + sg * 2, sy - 6), hexc('#c8408a'))
    c.put(c.poly([(sx, sy + 2), (sx + 1.6, sy + 5), (sx - 1.6, sy + 5)]), K['ink']); c.put(box(c, sx - 4, sy + 9, sx + 4, sy + 9), K['ink'])
    for k in range(-3, 4, 2):
        c.put(box(c, sx + k, sy + 8, sx + k, sy + 10), K['ink'])
    marigold(c, g, sx, sy - 7, 2.6, 0.3)
    finish(c, g, t, 9816, hexc('#ffb040'), hexc('#ff8ac4'), LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Vitrina
def vitrina_frame(f):
    t = f / FRAMES; c, g = blank(); night(c, g, t, '#140e22', '#1e1634', '#2c2048', '#2a1a1c', 57); ca = box(c, 2, 4, 57, 58); c.put(outline_mask(ca), K['ink']); c.put(ca, hexc('#6b4128')); c.put(ca & ~shift(ca, 1, 1), hexc('#a86a3c')); inn = box(c, 5, 7, 54, 55); c.put(inn, hexc('#1c1430')); c.put(box(c, 5, 30, 54, 32), hexc('#8a5636')); c.put(box(c, 5, 30, 54, 30), hexc('#c48a52')); hit = 15; fx, fy = 74.0, 31.0; foe_sigil(c, g, fx, fy, t, r=10.5, hit=f - hit); pts = [(14, 20), (30, 20), (46, 20), (14, 44), (30, 44), (46, 44)]
    for i, (x, y) in enumerate(pts):
        b = 1 + i * 2; a = f - b; on = 0 <= a and f < 20; pp = pop_of(f, b, 4); relic(c, g, x, y, i, 1.0 + 0.22 * pp, lit=0.4 + (0.8 if on else 0) + 1.5 * pp)
        if on:
            l = np.hypot(c.x - x, c.y - y) <= 9.5; g.add(l, LG['gold'], 0.14)
        burst(c, g, f, b, x, y, HOT, LG['gold'], 9820 + i, arm=7, count=5, reach=8)
        if 13 <= f <= 17:
            beam(c, g, x + 5, y, fx - 3, fy, HOT[:3], LG['gold'], 1 - max(0, f - 15) / 4.0, 1)
    gl = inn & ((np.abs(c.x - c.y * 0.6 - 4) < 2.5) | (np.abs(c.x - c.y * 0.6 - 10) < 0.8)); c.put(gl & (((c.x + c.y) % 2) < 1), K['white'], 0.35); c.put(box(c, 29, 7, 30, 55), hexc('#8a5636')); burst(c, g, f, hit, fx, fy, HOT, LG['gold'], 9828, arm=24, count=26, reach=24); finish(c, g, t, 9829, GOLD[0], VIO[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Altar de Reliquias
def altar_de_reliquias_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); hit = 6; go = 13; al = c.poly([(6, 44), (82, 44), (78, 50), (78, 60), (10, 60), (10, 50)]); c.put(outline_mask(al), K['ink']); c.put(al, STONE[1]); c.put(al & (c.y < 46), STONE[3]); c.put(al & (c.y >= 50) & (((c.x - 4) % 17) < 1), STONE[0]); ru = al & (c.y > 52) & (c.y < 57) & (((c.x * 3 + c.y * 5) % 13) < 2); c.put(ru, VIO[1]); g.add(ru, L['violet'], 0.8); lx, rx, y = 25.0, 63.0, 33.0; a = f - hit
    if f < hit or f >= 22:
        relic(c, g, lx, y, 0, 1.4, lit=0.4)
    elif a < 9:                                                        # it crumbles into light
        rng = np.random.RandomState(9831)
        for k in range(34):
            px, py = rng.uniform(-7, 7), rng.uniform(-9, 9); u = min(1.0, max(0.0, (a - rng.uniform(0, 2)) / 6.0)); qx = lerp(lx + px, rx + px * 0.4, ease_in_out(u)); qy = lerp(y + py, y, u) - 16 * math.sin(u * math.pi) * rng.uniform(0.5, 1.1); m = c.disc(qx, qy, 1.4 - 0.6 * u)
            c.put(m, (hexc('#f0b0a0'), hexc('#b8503c'))[k % 2] if u < 0.3 else HOT[k % 2]); g.add(m, LG['gold'], 0.4 + u)
    gold = go <= f < 22; relic(c, g, rx, y - (1.5 * math.sin(t * 4 * math.pi) if gold else 0), 2, 1.55 + 0.35 * pop_of(f, go), cols=(HOT[0], HOT[1], GOLD[1]) if gold else (STONE[3], STONE[2], STONE[1]), lit=1.6 if gold else 0.1)
    if gold:
        for k in range(8):
            an = k * math.pi / 4 + t * math.pi / 2; l = c.line(rx + math.cos(an) * 15, y + math.sin(an) * 15, rx + math.cos(an) * 20, y + math.sin(an) * 20); c.put(l, HOT[0]); g.add(l, LG['gold'], 1.0)
    burst(c, g, f, hit, lx, y, CRIM, LW['crimson'], 9832, arm=14, count=14, reach=15); burst(c, g, f, go, rx, y, HOT, LG['gold'], 9833, arm=24, count=22, reach=24); finish(c, g, t, 9834, VIO[0], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Reliquia Prestada
def reliquia_prestada_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); x, y = 44.0, 31.0; pe = c.poly([(x - 16, 45), (x + 16, 45), (x + 13, 49), (x + 11, 60), (x - 11, 60), (x - 13, 49)]); c.put(outline_mask(pe), K['ink']); c.put(pe, STONE[2]); c.put(pe & (c.y < 47), STONE[3]); c.put(pe & (c.x > x + 4), STONE[1]); cu = np.hypot((c.x - x) / 13.0, (c.y - 44) / 2.6) <= 1; c.put(cu, KG['crim3']); up = 0.0 if f < 4 else ease_in_out(min(1.0, (f - 4) / 5.0)) if f < 19 else 1 - ease_in_out((f - 19) / 5.0); ly = -46 * up; bob = (2.4 + 1.2 * math.sin(t * 4 * math.pi)) * up
    if up > 0.3:
        for k in range(12):
            an = k * math.pi / 6 + t * math.pi / 3; w = c.poly([(x, y), (x + math.cos(an - 0.09) * 44, y + math.sin(an - 0.09) * 44), (x + math.cos(an + 0.09) * 44, y + math.sin(an + 0.09) * 44)]); c.put(w & (((c.x + c.y) % 2) < 1), HOT[1], 0.4 * up); g.add(w, LG['gold'], 0.10 * up)
    relic(c, g, x, y + 3 - bob, 2, 1.75 + 0.25 * pop_of(f, 9), lit=0.8 + up); cx, cy = x + 21, y + 5; l = c.line(x + 8, y + 9 - bob, cx - 3, cy - 5); c.put(l, hexc('#d8c8a4')); lb = c.poly([(cx - 6, cy - 5), (cx + 7, cy - 7), (cx + 9, cy + 8), (cx - 4, cy + 10)]); c.put(outline_mask(lb), K['ink']); c.put(lb, hexc('#f0e4c4')); c.put(lb & ~erode(lb), hexc('#c0a070')); clock(c, g, cx + 1.5, cy + 1.5, 4.4, (t * 2) % 1, t % 1, glow=0.3)
    m = ((np.hypot((c.x - x) / 15.0, (c.y - 26 - ly) / 17.0) <= 1) & (c.y <= 26 + ly)) | box(c, x - 15, 26 + ly, x + 15, 44 + ly); e = m & ~erode(m); c.put(e, hexc('#bfe4ff'), 0.9); sh = m & (np.abs(c.x - (x - 9)) < 1.2) & (c.y > 18 + ly) & (c.y < 38 + ly); c.put(sh, K['white'], 0.8); c.put(m & (((c.x + c.y) % 4) < 1), hexc('#bfe4ff'), 0.18); kn = c.disc(x, 7.5 + ly, 2.2); c.put(outline_mask(kn), K['ink']); c.put(kn, GOLD[0])
    burst(c, g, f, 9, x, y, HOT, LG['gold'], 9841, arm=22, count=18, reach=24); finish(c, g, t, 9842, GOLD[0], CYA[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Leva Forzosa
def leva_forzosa_frame(f):
    t = f / FRAMES; c, g = blank(); rampart_night(c, g, t); hit = 6; war_horn(c, g, (3, 30), (7, 14), (24, 8), flare=0.4 * (hit <= f <= hit + 5))
    for k in range(3):
        a = f - hit - k * 2
        if 0 <= a <= 6:
            sound_rings(c, g, 27, 9, a, ang=0.5)
    for i in range(3):                                                 # those who were there; behind each, another
        b = hit + 3 + i * 2; a = f - b; x = 22 + i * 23; k = 0.0 if a < 0 else min(1.0, a / 4.0) if f < 21 else (24 - f) / 3.0
        if k > 0:
            soldado(c, g, x + 11, 33, t, 0.92, a=0.95 * k if f >= 21 else 0.95, rise=k if f < 21 else 1.0, lit=pop_of(f, b + 2))
            burst(c, g, f, b + 2, x + 11, 30, BLUE, LB, 9851 + i, arm=11, count=10, reach=12)
    for i in range(3):
        soldado(c, g, 22 + i * 23 - 5, 44, t, 1.05, lit=0.3)
    if 13 <= f < 22:
        number(c, g, 'x2', 73, 9, 2, 0.5 + pop_of(f, 13))
    finish(c, g, t, 9855, BLUE[0], GOLD[0], LB); return c, g


# ---------------------------------------------------------------------------------------- Ceremonia de Ascenso
def captain(c, g, x, y, s=1.0, a=1.0, t=0.0):
    """One Capitán: the same helm, shield and spear as a Soldado, in gold, with a crimson plume and a cloak."""
    P = lambda pts: c.poly([(x + px * s, y + py * s) for px, py in pts]); sw = math.sin(t * 4 * math.pi); ck = P([(-9, -2), (9, -2), (14 + sw, 18), (-14 + sw, 18)]); c.put(outline_mask(ck), K['ink'], a); c.put(ck, KG['crim2'], a); c.put(ck & (((c.x - x + (c.y - y) * 0.3 * np.sign(c.x - x)) % 6) < 2), KG['crim3'], a)
    sh = box(c, x + 14 * s, y - 26 * s, x + 14 * s + 1, y + 18 * s); tp = P([(14.5, -34), (18, -26), (14.5, -22), (11, -26)]); c.put(outline_mask(sh | tp), K['ink'], a); c.put(sh, GOLD[1], a); c.put(tp, HOT[1], a); c.put(tp & (c.x < x + 14.5 * s), HOT[0], a); g.add(tp, LG['gold'], 0.8 * a)
    pl = P([(-1, -21), (-8, -25), (-14 + sw, -19), (-13 + sw, -11), (-9, -15), (-2, -18)]); c.put(outline_mask(pl), K['ink'], a); c.put(pl, KG['crim4'], a); c.put(pl & (c.y < y - 19 * s), KG['crim5'], a); he = (np.hypot((c.x - x) / s, (c.y - y) / s + 12) <= 7.6) | P([(-7.6, -12), (7.6, -12), (6.4, -2), (0, 0), (-6.4, -2)]); c.put(outline_mask(he), K['ink'], a); c.put(he, GOLD[1], a); c.put(he & (c.x < x - 2 * s), HOT[1], a); c.put(he & (c.x < x - 4.5 * s) & (c.y < y - 11 * s), HOT[0], a); c.put(he & (c.x > x + 4 * s), GOLD[2], a); vi = P([(-5.6, -12.4), (5.6, -12.4), (5, -9.4), (1.2, -9.4), (1.2, -3), (-1.2, -3), (-1.2, -9.4), (-5, -9.4)]); c.put(vi, K['ink'], a)
    for sg in (-1, 1):
        e = np.hypot(c.x - x - sg * 3.2 * s, c.y - y + 11 * s) <= 1.0 * s; c.put(e, K['cyan4'], a); g.add(e, L['cyan'], 2.0 * a)
    hs = P([(-9.5, -1), (0, -3), (9.5, -1), (8.5, 9), (0, 17.5), (-8.5, 9)]); i = P([(-7.2, 0.8), (0, -0.8), (7.2, 0.8), (6.4, 8), (0, 14.6), (-6.4, 8)]); c.put(outline_mask(hs), K['ink'], a); c.put(hs, HOT[1], a); c.put(hs & (c.x + c.y < x + y - 1), HOT[0], a); c.put(i, KG['crim3'], a); c.put(i & (c.x < x), KG['crim4'], a); st = star5(c, x, y + 6 * s, 4.4 * s); c.put(st, HOT[0], a); g.add(st, LG['gold'], 0.9 * a); g.add(hs | he, LG['gold'], 0.10 * a)


def ceremonia_de_ascenso_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); hit = 9; a = f - hit; x = 44.0; xs = (9, 25, 63, 79)
    if hit - 1 <= f < 23:
        k = min(1.0, (f - hit + 2) / 4.0) * (1.0 if f < 21 else (23 - f) / 2.0); sh = (np.abs(c.x - x) <= 10 + (c.y * 0.16)); c.put(sh & (((c.x + c.y) % 2) < 1), HOT[1], 0.35 * k); g.add(sh, LG['gold'], 0.16 * k)
    for i, sx in enumerate(xs):
        gone = 0.0 if f < 4 else min(1.0, (f - 4) / 5.0) if f < 20 else max(0.0, 1 - (f - 20) / 3.0); soldado(c, g, sx, 44, t, 0.95, a=1 - 0.93 * gone, lit=0.3)
        if 4 <= f <= hit:
            u = ease_in_out((f - 4) / 5.0); px, py = lerp(sx, x, u), lerp(40, 32, u) - 9 * math.sin(u * math.pi); m = c.disc(px, py, 3.0); c.put(outline_mask(m), BLUE[1]); c.put(m, K['white']); g.add(m, LB, 1.6)
    if a >= 0:                                                         # the Capitán: the same light, taller and in gold
        al = 1.0 if f < 21 else (24 - f) / 3.0; captain(c, g, x, 38 + 16 * (1 - min(1.0, (a + 2) / 4.0)), 1.25 + 0.12 * pop_of(f, hit), al, t); gold_star(c, g, x, 5, 4.2 + 2 * pop_of(f, hit + 3)) if a >= 3 and f < 22 else None
    burst(c, g, f, hit, x, 32, HOT, LG['gold'], 9861, arm=28, count=26, reach=30); finish(c, g, t, 9862, BLUE[0], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Todos a Una
def todos_a_una_frame(f):
    t = f / FRAMES; c, g = blank(); siege_night(c, g, t); x, y = 44.0, 31.0; hits = (7, 10, 13); foe_sigil(c, g, x, y, t, r=12.0, hit=last_hit(f, hits)); n = 8; dist = 24.0
    if f < 5:
        d = dist + 2 * math.sin(f * 1.2)
    elif f < 17:
        q = (f - 5) % 3; d = (dist * 0.55, dist * 0.25, 0.0)[q] if f >= 5 else dist; d = (13.0, 6.0, 0.0)[(f - 5) % 3]
    else:
        d = lerp(0.0, dist, ease_in_out((f - 17) / 6.0))
    for i in range(n):                                                 # all the spears of the ring, at once
        an = i * 2 * math.pi / n + 0.39; ux, uy = math.cos(an), math.sin(an); tx, ty = x + ux * (6 + d), y + uy * (6 + d) * 0.92; u = (c.x - tx) * ux + (c.y - ty) * uy; v = -(c.x - tx) * uy + (c.y - ty) * ux; hd = (u >= 0) & (u <= 9) & (np.abs(v) <= 2.6 * np.clip(u / 3.0, 0, 1) * np.clip((10 - u) / 5.0, 0, 1) + 0.3); sh = (u > 8) & (u <= 46) & (np.abs(v) <= 0.9); m = hd | sh; c.put(outline_mask(m), K['ink']); c.put(sh, BLUE[2]); c.put(sh & (v < 0), BLUE[1]); c.put(hd, BLUE[0]); c.put(hd & (v < 0), K['white']); g.add(m, LB, 0.55)
    for i, h in enumerate(hits):
        burst(c, g, f, h, x, y, BLUE if i < 2 else HOT, LB if i < 2 else LG['gold'], 9871 + i, arm=14 + 9 * i, count=14 + 8 * i, reach=16 + 9 * i)
    shake(c, g, 1 if f in hits else 0, 0); finish(c, g, t, 9875, BLUE[0], FIRE[0], LB); return c, g


# ---------------------------------------------------------------------------------------- Resorte
def resorte_frame(f):
    t = f / FRAMES; c, g = blank(); night(c, g, t, '#10101c', '#1a1a2e', '#2a2438', '#1c1a26', 55); x, base = 44.0, 57.0; press = 8; h = lerp(27, 11, ease_in_out(min(1.0, f / 7.0))) if f < press else 24 + 5 * math.cos((f - press - 1) * 1.25) * math.exp(-(f - press) * 0.22) if f < 20 else lerp(24.0, 27.0, (f - 19) / 5.0); R = 8.0 if f < press + 1 else 8 + 4.5 * min(1.1, grow(f - press, 4)) if f < 20 else lerp(12.5, 8.0, (f - 19) / 5.0); top = base - h
    bs = box(c, x - 15, base - 1, x + 15, base + 3); c.put(outline_mask(bs), K['ink']); c.put(bs, K['steel1']); c.put(bs & (c.y < base), K['steel3']); co = 5
    for back in (True, False):                                         # the coils
        for k in range(co * 24):
            u = k / (co * 24.0); an = u * co * 2 * math.pi
            if (math.sin(an) < 0) != back:
                continue
            m = c.disc(x + math.cos(an) * 11, base - 2 - u * (h - 3) + math.sin(an) * 1.3, 1.5); c.put(dilate(m) & ~m & (c.px[..., :3].max(axis=2) < 0.5), K['ink']); c.put(m, K['steel0'] if back else K['steel3']); c.put(c.pixel(x + math.cos(an) * 11, base - 3 - u * (h - 3) + math.sin(an) * 1.3), K['steel1'] if back else K['white'])
    pl = box(c, x - 14, top - 2, x + 14, top + 1); c.put(outline_mask(pl), K['ink']); c.put(pl, GOLD[1]); c.put(pl & (c.y < top - 1), GOLD[0]); cy = top - 3 - R; jump = 0.0 if f < press or f > 17 else 4 * math.sin((f - press) / 9.0 * math.pi); charge(c, g, x, cy - jump, R, t, gain=1.0 + pop_of(f, press + 2))
    if f < press:
        for sg in (-1, 1):
            m = c.poly([(x + sg * 24 - 4, top - 10), (x + sg * 24 + 4, top - 10), (x + sg * 24, top - 4)]); c.put(outline_mask(m), K['ink']); c.put(m, HOT[1])
    elif f < 20:
        rising_chevrons(c, g, f, 15, 40, press, 10, HOT[0], LG['gold'], 3); rising_chevrons(c, g, f, 73, 40, press, 10, HOT[0], LG['gold'], 3)
    burst(c, g, f, press + 1, x, cy - jump, HOT, LG['gold'], 9881, arm=20, count=20, reach=22); finish(c, g, t, 9882, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Rompemontañas
def rompemontanas_frame(f):
    t = f / FRAMES; c, g = blank(); night_dunes(c, g, t); hit = 9; a = f - hit; op = 0.0 if a < 1 else min(1.0, a / 5.0) if f < 19 else max(0.0, 1 - (f - 19) / 5.0); px = 56.0; pts = [(24, 58), (32, 40), (38, 35), (45, 17), (51, 11), (56, 4), (62, 13), (67, 16), (73, 32), (80, 38), (92, 58)]; mo = c.poly(pts)
    for sg in (-1, 1):                                                 # its two halves
        cr = px + 3.0 * np.sin(c.y * 0.55) + 1.5 * np.sin(c.y * 1.3); hf = mo & ((c.x < cr) if sg < 0 else (c.x >= cr)); dx = int(round(sg * 8 * op)); hm = shift(hf, dx, int(round(2 * op))); sd = shift(mo & (c.x - 56 > -(c.y - 4) * 0.12 + 1.5 * np.sin(c.y * 0.7)), dx, int(round(2 * op))) & hm; sn = shift(mo & (c.y < 19 + 2.5 * np.sin(c.x * 0.9)), dx, int(round(2 * op))) & hm; c.put(outline_mask(hm), K['ink']); c.put(hm, hexc('#6a6088')); c.put(sd, hexc('#3c3458')); c.put(hm & (((c.x * 0.8 + c.y * 1.7) % 9) < 1), hexc('#4c4470')); c.put(sn, hexc('#e8ecff')); c.put(sn & sd, hexc('#a0a4d0'))
    if op > 0:
        gp = c.poly([(px - 1 - 8 * op, 6), (px + 1 + 8 * op, 6), (px + 1 + 5 * op, 60), (px - 1 - 5 * op, 60)]) & (np.abs(c.x - px - 3.0 * np.sin(c.y * 0.55)) < 8 * op - 1); c.put(gp, HOT[1], 0.9 * op); c.put(gp & (np.abs(c.x - px - 3.0 * np.sin(c.y * 0.55)) < 4 * op), HOT[0], op); g.add(gp, LG['gold'], 1.0 * op)
    if f < hit + 7:                                                    # her fist, with the whole Carga in it
        u = 0.0 if f < 5 else min(1.0, (f - 5) / 4.0) ** 1.8; fx = lerp(12, 38, u) - (3 if 2 <= f < 5 else 0); al = 1.0 if a < 3 else max(0.0, 1 - (a - 2) / 5.0); fy = 34.0; m = np.zeros((AH, AW), bool)
        for k in range(4):
            m |= c.disc(fx + 7, fy - 6 + k * 4, 2.9)
        m |= box(c, fx - 6, fy - 8, fx + 6, fy + 8); th = c.disc(fx + 1, fy + 8, 3) | box(c, fx - 4, fy + 6, fx + 2, fy + 10); arm = box(c, -2, fy - 6, fx - 7, fy + 6); c.put(outline_mask(m | th | arm), K['ink'], al); c.put(m | th, HOT[1], al); c.put((m | th) & (c.x + c.y < fx + fy - 2), HOT[0], al); c.put(arm, KG['crim3'], al); c.put(arm & (c.y < fy - 3), KG['crim5'], al)
        for k in range(1, 4):
            c.put(box(c, fx + 3, fy - 8 + k * 4, fx + 9, fy - 8 + k * 4), GOLD[2], al)
        g.add(m, LG['gold'], 0.6 * al); ring(c, g, fx, fy, 14 + 1.5 * math.sin(f), HOT[1], LG['gold'], 0.7 * al)
    burst(c, g, f, hit, 47, 34, HOT, LG['gold'], 9891, arm=30, count=34, reach=34, gravity=0.1); dust_puffs(c, px, 57, f, hit + 1, 14, 28, seed=9892, big=1.3); shake(c, g, 2 if a == 0 else -2 if a == 1 else 1 if a == 2 else 0, 0); finish(c, g, t, 9893, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Corona de Heridas
def corona_de_heridas_frame(f):
    t = f / FRAMES; c, g = blank(); red_chapel(c, g, t); x, y = 44.0, 39.0; n = 6; join = 9; hit = 13; k = 0.0 if f < 3 else ease_in_out(min(1.0, (f - 3) / 6.0)) if f < 20 else 1 - ease_in_out((f - 20) / 4.0)
    for i in range(n):                                                 # they come round and stand up as the points of a crown
        an = i * 2 * math.pi / n + t * 2 * math.pi; ox, oy = x + math.cos(an) * 33, 32 + math.sin(an) * 20; sx = x - 17.5 + i * 7; sy = 21 - (3.0 if i in (2, 3) else 0.0) + abs(i - 2.5) * 1.6; wound(c, g, lerp(ox, sx, k), lerp(oy, sy, k), lerp(0.85, 0.95, k), ang=lerp(math.sin(an) * 0.3, (i - 2.5) * 0.17, k), lit=0.3 + 0.8 * (f >= join and f < 20))
    if k > 0.85:
        bd = (np.abs(c.y - 32) <= 2.8) & (np.abs(c.x - x) <= 22 - (c.y - 32) * 0.5); c.put(outline_mask(bd), K['ink']); c.put(bd, HOT[1]); c.put(bd & (c.y < 30.5), HOT[0]); g.add(bd, LG['gold'], 0.5)
        for q in range(5):
            m = c.disc(x - 16 + q * 8, 32, 1.4); c.put(m, KG['crim4']); g.add(m, LW['crimson'], 0.8)
    n2 = min(6, max(0, f - join + 1)) if f < 22 else 0; times(c, g, x, 49, 0.75 + 0.14 * n2 + 0.35 * pop_of(f, hit), 0.4 + 0.12 * n2)
    for sg in (-1, 1):
        for q in range(3):
            yy = (t * 1 + q / 3.0) % 1; m = c.disc(x + sg * (12 + q * 5), 37 + yy * 24, 1.2); c.put(m, KG['crim4'], 1 - yy) if k > 0.8 else None
    burst(c, g, f, join, x, 24, CRIM, LW['crimson'], 9901, arm=18, count=18, reach=22); burst(c, g, f, hit, x, 49, HOT, LG['gold'], 9902, arm=22, count=18, reach=22); finish(c, g, t, 9903, KG['crim4'], GOLD[0], LW['crimson']); return c, g


# ---------------------------------------------------------------------------------------- Todo el Arsenal
def todo_el_arsenal_frame(f):
    t = f / FRAMES; c, g = blank(); armory(c, g, t); x, y = 52.0, 33.0; hits = (3, 8, 13, 18); foe_sigil(c, g, x, y, t, r=11.0, hit=last_hit(f, hits)); i = min(3, max(0, (f + 2) // 5)); h = hits[i]; a = f - h
    if f < 22 and a <= 3:
        gh = None
        if i == 0:
            d = (-34, -22, 0, -2, -6)[max(0, min(4, a + 2))]; lance(c, g, x + d, y + d * -0.28 * -1 * 0.4, 0.12, hot=1.0 if a == 0 else 0.0)
        elif i == 1:
            an = (-2.5, -1.9, 0.35, 0.45, 0.55, 0.55)[max(0, min(5, a + 2))]; px, py = 24, 48; headsman(c, g, px + math.cos(an) * 27, py + math.sin(an) * 27 if a >= 0 else 48 + math.sin(an) * 25, an, hot=1.0 if a == 0 else 0.0) if a < 0 else headsman(c, g, x - 5, y - 4 + a, 0.55, hot=1.0 if a == 0 else 0.2)
        elif i == 2:
            bx, by = ((86, 4), (74, 10), (x, y), (x - 5, y + 9), (x - 12, y + 16), (x - 14, y + 18))[max(0, min(5, a + 2))]; flail(c, g, 80, 56, -2.1, bx, by, hot=1.0 if a == 0 else 0.0)
        else:
            an = (-0.4, -0.8, -1.9, -2.2, -2.4, -2.4)[max(0, min(5, a + 2))]; reaper(c, g, 66 if a < 0 else 58, 16 if a < 0 else 19, an, hot=1.0 if a == 0 else 0.0)
    for j, hh in enumerate(hits):
        q = f - hh
        if 0 <= q <= 4:
            slash_line(c, g, x, y, (0.1, 0.9, -0.9, 0.0)[j], 24, 4.0 * (1 - q / 5.0), CRIM_PAL if j < 3 else GOLD_PAL, LW['crimson'] if j < 3 else LG['gold'], 1 - q / 6.0)
        burst(c, g, f, hh, x, y, CRIM if j < 3 else HOT, LW['crimson'] if j < 3 else LG['gold'], 9911 + j, arm=12 + 5 * j, count=12 + 5 * j, reach=14 + 5 * j); on = q >= 0 and f < 23; m = c.disc(9 + j * 9, 7, 2.6); c.put(outline_mask(m), K['ink']); c.put(m, HOT[1] if on else STONE[1]); g.add(m, LG['gold'], 0.8 if on else 0.0)
    shake(c, g, 1 if f in hits else 0, 0); finish(c, g, t, 9916, KG['crim4'], GOLD[0], LW['crimson']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v) and v.__module__ == __name__}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
