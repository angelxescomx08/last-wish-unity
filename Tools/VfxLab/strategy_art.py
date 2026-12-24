"""Animated pixel-art illustrations for the strategy cards (Domain StrategyContent; 88x64, 24 frames at 12 fps, seamless loop), first
part: the mage's Grimorio (the inks that write on his Página) and Relojería (the Citas), and the props the other strategy_art modules
share. Same vocabulary as the rest (docs/art-style.md): no figure, each picture is the rule drawn whole on every loop.
  pagina_en_blanco     Página en Blanco (hace lo que tenga escrito): the lines of a parchment light up in order and each one flies at a sigil.
  tinta_roja           Tinta Roja (escribe: 6 de daño): a red drop falls on the sheet and runs into a line with an edge.
  tinta_elemental      Tinta Elemental (escribe tu último elemento): an element dives into the well and the line comes out in its ink.
  tinta_de_plata       Tinta de Plata (escribe: roba 1): a line of silver opens and a card climbs out of it.
  tinta_invisible      Tinta Invisible (la Página cuesta 1 menos): the candle passes, a hidden line shows and a crystal fades away.
  tinta_de_eco         Tinta de Eco (repite todo lo de encima): the line sends the ones above it back twice, four times, eight.
  grimorio_viviente    Grimorio Viviente (tu Página se lee sola): a heavy card falls, the book opens its eye and shoots what it holds.
  carta_al_futuro      Carta al Futuro (Cita: maná y cartas): a letter goes into the clock and comes out later full of crystals.
  escudo_de_manana     Escudo de Mañana (dos Citas de escudo): two days of the calendar, a shield rises on each one when it comes.
  meteoro_perezoso     Meteoro Perezoso (Cita en 3 turnos): a sleepy meteor comes down step by step, yawns and falls at last.
  adelantar_el_reloj   Adelantar el Reloj (Citas 1 turno antes): the hand jumps ahead and the mark it reaches goes off.
  cita_doble           Cita Doble (duplica tus Citas): the pinned dates split and there are twice as many.
  el_dia_senalado      El Día Señalado (3 el mismo día: el triple): three comets meet on the day ringed in gold and burst in threes.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask, star4
from mage_art import sparks, ellipse_ring, flame
from warrior_art import shake
from rogue_pool_art import mana_drop
from rogue_pool_art_3 import card_rot, slash_line
from rogue_pool_art_4 import nebula
from rogue_pool_art_5 import type_card
from rogue_pool_art_6 import clock_tower
from warrior_pool_art import foe_sigil, shield, KW, LW
from warrior_pool_art_3 import standing_stones
from warrior_pool_art_4 import ward_n, mountain_top
from mage_pool_art import KG, LG, lerp, smoke, elem_glyph, arcane_hall, wizard_tower, candle_crypt, night_badlands, fire_burst, reaction_burst, ELEM
from mage_pool_art_4 import meteor
from unique_art import blank, finish, flash_star, eye, CRIM, GOLD, WARM, BLUE, LB
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from combo_art_2 import KINDS, PINK, FIRE
from combo_art_3 import PAPER

SILVER = (hexc('#ffffff'), hexc('#cdd8ee'), hexc('#7d8bb0'))
SHEET = (hexc('#fbf3dc'), hexc('#ead9b0'), hexc('#b99a68'), hexc('#7a5f3c'))
LSILVER = np.array([0.55, 0.65, 0.9, 1])
INKS = {'red': (KW['crim5'], KW['crim4'], KW['crim2'], LW['crimson']), 'fire': (KG['fire5'], KG['fire3'], KG['fire1'], LG['fire'] if 'fire' in LG else LG['gold']),
        'water': (CYA[0], BLUE[1], BLUE[2], LB), 'earth': (KG['clay5'], KG['clay4'], KG['clay2'], LG['clay']), 'air': (K['white'], CYA[0], CYA[2], L['cyan']),
        'silver': (*SILVER, LSILVER), 'echo': (K['white'], K['violet4'], K['violet2'], L['violet'])}


def sheet(c, g, x, y, w=15, h=20, ang=0.0, lit=0.0):
    """A sheet of parchment centred at (x, y); half width w, half height h. Returns its local axes for the writing."""
    co, si = math.cos(ang), math.sin(ang); dx, dy = c.x - x, c.y - y; lx, ly = dx * co + dy * si, -dx * si + dy * co
    m = (np.abs(lx) <= w + 0.6 * np.sin(ly * 0.7)) & (np.abs(ly) <= h)
    c.put(outline_mask(m), K['ink']); c.put(m, SHEET[1]); c.put(m & (lx < w * 0.35) & (ly < h * 0.5), SHEET[0]); c.put(m & (np.abs(lx) > w - 1.2), SHEET[2]); c.put(m & (np.abs(ly) > h - 1.0), SHEET[2])
    for s in (-1, 1):
        r = (np.abs(ly - s * h) <= 1.6) & (np.abs(lx) <= w + 1.5); c.put(outline_mask(r), K['ink']); c.put(r, SHEET[1]); c.put(r & (ly < s * h), SHEET[0]); c.put(r & (np.abs(lx) > w), SHEET[3])
    if lit > 0:
        g.add(m, LG['gold'], 0.07 * lit)
    return lx, ly, m


def writing(c, g, lx, ly, row, kind, k=1.0, hot=0.0, w=11.0, seed=0):
    """One written line at local height `row`; k 0..1 = how much of it is written."""
    cols = INKS[kind]; wave = 0.55 * np.sin(lx * 1.5 + seed) + 0.35 * np.sin(lx * 0.7 + seed * 2.1)
    m = (np.abs(ly - row - wave) <= 0.95) & (lx >= -w) & (lx <= -w + 2 * w * k) & (((lx + seed * 3) % 7.3) > 0.9)
    top, low = (cols[2], hexc('#46527a')) if kind == 'silver' else (cols[1], cols[2])       # ink dark enough to read on parchment: the light never eats it
    c.put(m, top); c.put(m & (ly > row + wave), low); g.add(m, cols[3], 0.05 + 0.28 * hot); g.add(dilate(dilate(m)) & ~dilate(m), cols[3], 0.10 + 0.35 * hot)
    return m


def quill(c, g, x, y, ang=-0.9, cols=VIO, s=1.0):
    """A feather pen with its tip at (x, y)."""
    ux, uy = math.cos(ang), math.sin(ang); dx, dy = (c.x - x) / s, (c.y - y) / s; u, v = dx * ux + dy * uy, -dx * uy + dy * ux
    f = (u > 5) & (u < 25) & (np.abs(v) <= 3.4 * np.sin(np.clip((u - 5) / 20.0, 0, 1) * math.pi) ** 0.7) & ~((np.abs(u - 17) < 0.8) & (v > 0.8)) & ~((np.abs(u - 11) < 0.7) & (v < -0.8))
    n = (u >= 0) & (u <= 6) & (np.abs(v) <= 0.4 + u * 0.14)
    c.put(outline_mask(f | n), K['ink']); c.put(f, cols[1]); c.put(f & (v < 0), cols[0]); c.put(f & (v > 2), cols[2]); c.put((u > 4) & (u < 24) & (np.abs(v) < 0.5), K['white']); c.put(n, GOLD[1]); c.put(n & (u < 2), K['ink'])


def inkwell(c, g, x, y, cols, glow=0.3, s=1.0):
    """A glass well with a gold neck."""
    b = (np.abs(c.x - x) <= 6 * s) & (c.y >= y - 5 * s) & (c.y <= y + 5 * s) & ~((np.abs(c.x - x) > 5 * s) & (np.abs(c.y - y) > 4 * s)); n = (np.abs(c.x - x) <= 3.6 * s) & (c.y >= y - 8 * s) & (c.y < y - 5 * s)
    c.put(outline_mask(b | n), K['ink']); c.put(b, hexc('#24304e')); i = erode(b) & (c.y > y - 2.5 * s); c.put(i, cols[2]); c.put(i & (c.y < y - 0.6 * s), cols[1]); c.put(b & (c.x < x - 4.6 * s), hexc('#9fc6e8')); c.put(n, GOLD[2]); c.put(n & (c.y < y - 7 * s), GOLD[0]); g.add(i, cols[3], glow)


def clock(c, g, x, y, r, minute, hour=None, marks=(), glow=0.2, face=None):
    """A gold-rimmed clock; minute/hour in turns (0 = twelve). marks: (turn, colours, light, lit) gems on the rim."""
    q = np.hypot(c.x - x, c.y - y); d = q <= r; c.put(outline_mask(d), K['ink']); c.put(d, GOLD[2]); c.put(d & (c.x + c.y < x + y - r * 0.5), GOLD[0]); i = q <= r - 2.2; c.put(i, K['ink']); i = q <= r - 3; c.put(i, face if face is not None else hexc('#241c3e')); c.put(i & (c.y < y - r * 0.35), hexc('#332a56') if face is None else face); g.add(d & ~i, LG['gold'], glow)
    for k in range(12):
        a = k * math.pi / 6; c.put(c.disc(x + math.sin(a) * (r - 5), y - math.cos(a) * (r - 5), 0.9 if k % 3 == 0 else 0.6), GOLD[0] if k % 3 == 0 else GOLD[2])
    for turn, cols, light, lit in marks:
        a = turn * 2 * math.pi; mx, my = x + math.sin(a) * (r - 1.2), y - math.cos(a) * (r - 1.2); m = np.abs(c.x - mx) + np.abs(c.y - my) <= 3.4; c.put(outline_mask(m), K['ink']); c.put(m, cols[1] if lit < 0.5 else cols[0]); c.put(np.abs(c.x - mx) + np.abs(c.y - my) <= 1.4, K['white'] if lit >= 0.5 else cols[0]); g.add(dilate(m), light, 0.3 + 1.2 * lit)
    for turn, ln, w, col in (((hour if hour is not None else minute / 12.0), 0.5, 1, K['white']), (minute, 0.78, 0, GOLD[0])):
        a = turn * 2 * math.pi; l = c.line(x, y, x + math.sin(a) * (r - 3) * ln, y - math.cos(a) * (r - 3) * ln); m = dilate(l) if w else l; c.put(dilate(m) & ~m & i, K['ink']); c.put(m, col); g.add(l, LG['gold'], 0.4)
    c.put(c.disc(x, y, 1.8), GOLD[0]); c.put(c.disc(x, y, 0.8), K['ink'])


def leaf(c, g, x, y, w, h, days=None, lit=(), ringed=None, ang=0.0, a=1.0):
    """A leaf of a calendar: a red band with rings over a grid of days. lit: indexes that glow; ringed: the one circled in gold. Returns the centre of every day."""
    co, si = math.cos(ang), math.sin(ang); dx, dy = c.x - x, c.y - y; lx, ly = dx * co + dy * si, -dx * si + dy * co; m = (np.abs(lx) <= w) & (np.abs(ly) <= h)
    c.put(outline_mask(m), K['ink'], a); c.put(m, SHEET[1], a); c.put(m & (lx < w * 0.4) & (ly < h * 0.6), SHEET[0], a); band = m & (ly < -h + 5); c.put(band, KW['crim3'], a); c.put(band & (ly < -h + 1.4), KW['crim5'], a); c.put(m & (ly > h - 1.2), SHEET[2], a)
    for s in (-0.55, 0.55):
        r = (np.abs(lx - s * w) <= 0.9) & (np.abs(ly + h) <= 2.6); c.put(outline_mask(r), K['ink'], a); c.put(r, GOLD[0], a)
    cols, rows = days or (4, 3); spots = []
    for j in range(rows):
        for i in range(cols):
            px, py = -w + (i + 0.5) * 2 * w / cols, -h + 6 + (j + 0.5) * (2 * h - 7) / rows; n = j * cols + i; on = n in lit
            b = (np.abs(lx - px) <= w / cols - 1.3) & (np.abs(ly - py) <= (h - 3.5) / rows - 1.0); c.put(b, SHEET[2] if not on else GOLD[1], a * (0.55 if not on else 1)); spots.append((x + px * co - py * si, y + px * si + py * co))
            if on:
                g.add(b, LG['gold'], 0.35 * a)
            if ringed == n:
                rr = np.abs(np.hypot((lx - px) / (w / cols + 1.2), (ly - py) / ((h - 3.5) / rows + 1.6)) - 1) < 0.2; c.put(rr, KW['crim4'], a); g.add(rr, LW['crimson'], 0.6)
    return spots


# ---------------------------------------------------------------------------------------- Página en Blanco
PB = (('red', 5), ('fire', 9), ('water', 13), ('silver', 17))


def pagina_en_blanco_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); bob = math.sin(t * 2 * math.pi) * 1.0; fx, fy = 72.0, 30.0
    hit = last_hit(f, [h + 3 for _, h in PB]); foe_sigil(c, g, fx, fy, t, r=9.0, hit=hit)
    lx, ly, _ = sheet(c, g, 27, 32 + bob, 15, 21, -0.06, lit=1.0 if f in (4, 5) else 0.3)
    for i, (k, h) in enumerate(PB):
        hot = max(0.0, 1 - abs(f - h) / 2.5); writing(c, g, lx, ly, -13 + i * 8, k, 1.0, hot, seed=i); a = f - h; cols = INKS[k]
        if 0 <= a <= 3:
            u = (a + 0.6) / 3.6; x0, y0 = 42, 20 + i * 8 + bob; px, py = lerp(x0, fx, u), lerp(y0, fy, u) - math.sin(u * math.pi) * (9 - 6 * i)
            for j in range(6):
                v = max(0.0, u - j * 0.05); m = c.disc(lerp(x0, fx, v), lerp(y0, fy, v) - math.sin(v * math.pi) * (9 - 6 * i), 2.6 - j * 0.36); c.put(m, cols[1] if j else cols[0]); g.add(m, cols[3], 1.0 - 0.13 * j)
        burst(c, g, f, h + 3, fx, fy, cols[:3], cols[3], 7001 + i, arm=10 + 2 * i, count=9, reach=11)
    finish(c, g, t, 7005, GOLD[0], VIO[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- the inks
def desk(c, g, t):
    candle_crypt(c, g, t); top = c.rect(0, 52, AW - 1, 63); c.put(top, hexc('#2c1a16')); c.put(c.rect(0, 52, AW - 1, 52), hexc('#7a4a30')); c.put(c.rect(0, 53, AW - 1, 54), hexc('#4a2c20'))


def tinta_roja_frame(f):
    t = f / FRAMES; c, g = blank(); desk(c, g, t); cols = INKS['red']; k = min(1.0, max(0.0, (f - 7) / 6.0)) if f < 22 else 1 - (f - 21) / 3.0
    lx, ly, _ = sheet(c, g, 54, 33, 23, 17, 0.03, 0.4)
    for i, r in enumerate((-10, -4)):
        writing(c, g, lx, ly, r, 'echo', 1.0, 0.0, 17, i)
    m = writing(c, g, lx, ly, 5, 'red', k, 1.0 if 13 <= f <= 17 else 0.3, 17, 3)
    inkwell(c, g, 15, 47, cols, 0.5, 1.15)
    if f < 7:
        u = f / 6.0; px, py = lerp(16, 37, u), lerp(34, 38, u) - math.sin(u * math.pi) * 16; d = c.disc(px, py, 2.6); c.put(outline_mask(d), K['ink']); c.put(d, cols[1]); c.put(c.disc(px - 0.8, py - 0.8, 1.0), K['white']); g.add(dilate(d), cols[3], 0.9)
    quill(c, g, 37 + 34 * k if 7 <= f < 14 else 73 - (f - 13) * 0.4 if 14 <= f < 22 else 37 + 34 * k, 38 - (0 if f % 2 else 1), -0.95, VIO, 0.95)
    a = f - 14
    if 0 <= a <= 5:                                                    # the line has an edge
        slash_line(c, g, 54, 38, 0.03, 24, 3.4 * (1 - a / 6.0), (KW['crim1'], KW['crim3'], KW['crim5'], K['white']), LW['crimson'], 1 - a / 7.0)
    burst(c, g, f, 14, 74, 38, CRIM, LW['crimson'], 7011, arm=13, count=14, reach=12); finish(c, g, t, 7012, CRIM[0], GOLD[1], LW['crimson']); return c, g


def tinta_elemental_frame(f):
    t = f / FRAMES; c, g = blank(); desk(c, g, t); half = f // 12; q = f % 12; kind = ('fire', 'water')[half]; cols = INKS[kind]; lx, ly, _ = sheet(c, g, 58, 34, 20, 17, -0.03, 0.3)
    for j, k0 in enumerate(('fire', 'water')):
        done = (half == 0 and j == 0 and q >= 5) or (half == 1 and (j == 0 or q >= 5)); amt = min(1.0, (q - 4) / 5.0) if half == j else 1.0
        if done:
            writing(c, g, lx, ly, -6 + j * 9, k0, amt * (1.0 if f < 22 else 1 - (f - 21) / 3.0), 1.0 if half == j and q >= 8 else 0.4, 15, j + 1)
    for i, k1 in enumerate(KINDS):                                     # the four wait round the well
        a = -math.pi / 2 + (i - 1.5) * 0.72; px, py = 17 + math.cos(a) * 17, 42 + math.sin(a) * 27
        if k1 == kind and q < 5:
            u = max(0.0, (q - 1) / 3.0); px, py = lerp(px, 17, u), lerp(py, 40, u)
        elif k1 == kind:
            continue
        elem_glyph(c, g, px, py, k1, s=1.35 if k1 == kind else 1.0, a=1.0 if k1 == kind else 0.6, gain=1.4 if k1 == kind else 0.5, t=t)
    inkwell(c, g, 17, 48, cols, 0.9, 1.2); burst(c, g, f, half * 12 + 4, 17, 40, cols[:3], cols[3], 7021 + half, arm=11, count=12, reach=10)
    amt = min(1.0, max(0.0, (q - 4) / 5.0)); quill(c, g, 44 + 28 * amt, 29 + half * 9, -0.95, VIO, 0.9); flash_star(c, g, f, half * 12 + 9, 73, 28 + half * 9, 10, cols, cols[3], 1.3)
    finish(c, g, t, 7022, GOLD[0], VIO[1], LG['gold']); return c, g


def tinta_de_plata_frame(f):
    t = f / FRAMES; c, g = blank(); desk(c, g, t); lx, ly, _ = sheet(c, g, 44, 38, 27, 14, 0.0, 0.3); k = min(1.0, f / 7.0) if f < 21 else 1 - (f - 20) / 4.0
    writing(c, g, lx, ly, -7, 'echo', 1.0, 0.0, 21, 1); writing(c, g, lx, ly, 3, 'silver', k, 1.0 if f >= 7 else 0.5, 21, 4); up = f - 9
    if up >= 0 and f < 22:                                             # the silver opens like a slot
        u = ease_out(min(1.0, up / 6.0)); y0 = 40 - 24 * u; keep = c.y < 41; c2, g2 = blank(); type_card(c2, g2, 44, y0 + 2, 'skill', size=1.45, glow=0.8); m = keep & (c2.px[..., 3] > 0.5); c.px[m] = c2.px[m]; g.px[m, :3] += g2.px[m, :3]
        gl = (np.abs(c.x - 44) < 9 + 2 * math.sin(f)) & (c.y < 41) & (c.y > y0); g.add(gl & (c.y < 24), LSILVER, 0.22); beam(c, g, 34, 41, 54, 41, SILVER, LSILVER, 1.0)
        for i in range(3):
            ring(c, g, 44, 41, 6 + ((up + i * 3) % 9) * 2.2, SILVER[1], LSILVER, 0.7 * (1 - ((up + i * 3) % 9) / 9.0), 0.6, 0.28)
    inkwell(c, g, 10, 49, INKS['silver'], 0.6); quill(c, g, 23 + 42 * k if f < 8 else 78, 41 if f < 8 else 46, -0.95 if f < 8 else -1.3, VIO, 0.9); burst(c, g, f, 9, 44, 40, SILVER, LSILVER, 7031, arm=14, count=14, reach=16); finish(c, g, t, 7032, SILVER[0], VIO[1], LSILVER); return c, g


def tinta_invisible_frame(f):
    t = f / FRAMES; c, g = blank(); desk(c, g, t); lx, ly, m = sheet(c, g, 38, 34, 27, 18, 0.0, 0.0); sweep = 6 + 64 * (0.5 - 0.5 * math.cos(t * 2 * math.pi)); near = np.clip(1 - np.abs(c.x - sweep) / 17.0, 0, 1)
    for i, r in enumerate((-10, -2, 6)):
        w = 0.55 * np.sin(lx * 1.5 + i) + 0.35 * np.sin(lx * 0.7 + i * 2.1); l = (np.abs(ly - r - w) <= 0.95) & (np.abs(lx) <= 21) & (((lx + i * 3) % 7.3) > 0.9); c.put(l, SHEET[2], 0.18); c.put(l, K['violet3'], np.clip(near * 1.6, 0, 1)); g.add(l & (near > 0.1), L['violet'], near * 0.3)
    g.add(m & (near > 0), LG['gold'], near * 0.10); y = 55 - 2.0 * abs(math.sin(t * 2 * math.pi)); st = c.rect(int(sweep) - 2, int(y) - 6, int(sweep) + 2, 63); c.put(outline_mask(st), K['ink']); c.put(st, SHEET[1]); c.put(st & (c.x < sweep - 0.5), SHEET[0]); flame(c, g, sweep, y - 6, 9.0, 5.0, t, 0.2, gain=1.3)
    k = 1.0 if f < 8 else max(0.0, 1 - (f - 8) / 5.0) if f < 19 else (f - 18) / 6.0                                                                # the crystal nobody has to pay
    if k > 0.05:
        c2, g2 = blank(); mana_drop(c2, g2, 77, 26, 2.2); mm = (c2.px[..., 3] > 0.5) & (c.B < k); c.px[mm] = c2.px[mm]; g.px[mm, :3] += g2.px[mm, :3]
    d = np.abs(c.x - 77) / 5.8 + np.abs(c.y - 26) / 9.4; o = np.abs(d - 1) < 0.13; c.put(o & (((c.x + c.y + f) % 4) < 2), CYA[1], 0.9); g.add(o, L['cyan'], 0.4)
    if 8 <= f <= 13:
        sparks(c, g, f, 8, 77, 26, 7041, 16, (0.8, 2.2), 6, BLUE, LB, gravity=-0.05)
    finish(c, g, t, 7042, VIO[0], GOLD[1], L['violet']); return c, g


def tinta_de_eco_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); step = min(3, f // 6); q = f % 6; lx, ly, _ = sheet(c, g, 22, 32, 15, 23, 0.0, 0.3)
    for i, k in enumerate(('red', 'water')):
        writing(c, g, lx, ly, -15 + i * 6, k, 1.0, 0.8 if q < 2 else 0.2, 11, i)
    e = writing(c, g, lx, ly, 2, 'echo', 1.0, 1.0 if q < 3 else 0.4, 11, 5)
    for i in range(2):                                                 # the voice of the line
        r = 3 + ((f * 1.3 + i * 5) % 10); ring(c, g, 22, 35, r, VIO[0], L['violet'], 0.8 * (1 - r / 13.0), 0.7, 0.42)
    n = 2 ** step
    for j in range(n):                                                 # 1, 2, 4, 8 answers
        col, row = j % 2, j // 2; px, py = 52 + col * 21, 9 + row * 13.5 if n > 2 else 24 + col * 0; age = min(1.0, (q + 1) / 3.0) if j >= n // 2 else 1.0; fade = 1.0 if f < 22 else 1 - (f - 21) / 3.0
        for i, k in enumerate(('red', 'water')):
            cols = INKS[k]; yy = py + i * 5; m = (np.abs(c.y - yy - 0.5 * np.sin(c.x * 1.4 + j)) <= 1.0) & (np.abs(c.x - px) <= 8.5 * age) & (((c.x + j * 3) % 6.3) > 0.8); c.put(dilate(m) & ~m, K['ink'], fade); c.put(m, cols[1] if (q > 1 or j < n // 2) else cols[0], fade); g.add(dilate(m), cols[3], (0.9 if j >= n // 2 and q < 3 else 0.35) * fade)
    for i in range(4):
        burst(c, g, f, i * 6, 37 if i == 0 else 60, 32, (K['white'], VIO[0], VIO[1]), L['violet'], 7051 + i, arm=8 + 3 * i, count=6 + 4 * i, reach=10 + 5 * i, gravity=0.0)
    finish(c, g, t, 7055, VIO[0], CYA[0], L['violet']); return c, g


def grimorio_viviente_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); land, wake = 6, 9; op = 0.0 if f < wake else min(1.0, (f - wake + 1) / 3.0) if f < 20 else max(0.0, 1 - (f - 20) / 4.0); x, y = 37.0, 38.0; jolt = -2 if land <= f <= land + 1 else 0
    b = c.poly([(x - 24, y + 12), (x + 24, y + 12), (x + 21, y + 19), (x - 21, y + 19)]); c.put(outline_mask(b), K['ink']); c.put(b, KG['shelf2']); lift = 11 * op
    for s in (-1, 1):                                                  # two swollen halves that open like jaws
        p = c.poly([(x, y + 12), (x + s * 22, y + 9 - lift * 0.4), (x + s * 21, y - 4 - lift), (x, y + 1)]); c.put(outline_mask(p), K['ink']); c.put(p, K['violet1']); q = c.poly([(x, y + 9), (x + s * 20, y + 6 - lift * 0.4), (x + s * 19, y - 4 - lift), (x, y)]); c.put(q, SHEET[1]); c.put(q & (((c.y * 1.0 + s * c.x * 0.25) % 4) < 1), SHEET[2]); c.put(q & (np.abs(c.x - x) > 16), SHEET[0])
        for i in range(5):                                             # teeth of torn paper
            tx = x + s * (3 + i * 3.8); th = c.poly([(tx - 1.7, y + 1 - lift * 0.18 * i - 4 * op * i / 5), (tx + 1.7, y + 1 - lift * 0.18 * i - 4 * op * i / 5), (tx, y - 4 - 4 * op - lift * 0.18 * i)]); c.put(outline_mask(th) & ~q, K['ink'], op); c.put(th, K['white'], op)
    eye(c, g, x, y - 12 - 4 * op, op, 0.7 if f > 12 else 0.0, (K['violet1'], K['violet3'], K['violet4'], K['white']), L['violet'], w=11.0, gain=1.2) if op > 0.05 else None
    if f < land + 3:                                                   # the heavy card that wakes it
        type_card(c, g, x, lerp(-8, y - 6, min(1.0, f / float(land)) ** 1.6) + (3 if f > land else 0), 'power', size=1.35, glow=0.6, alpha=1.0 if f <= land else 0.6); mana_drop(c, g, x - 13, max(3, f * 2.0), 1.1); mana_drop(c, g, x + 13, max(3, f * 2.0), 1.1)
    foe_sigil(c, g, 77, 20, t, r=6.5, hit=last_hit(f, (13, 15, 17)))
    for i, (h, k) in enumerate(((10, 'red'), (12, 'fire'), (14, 'water'))):
        a = f - h; cols = INKS[k]
        if 0 <= a <= 2:
            beam(c, g, lerp(x, 77, a / 3.0), lerp(y - 14, 20, a / 3.0), lerp(x, 77, (a + 1) / 3.0), lerp(y - 14, 20, (a + 1) / 3.0), cols[:3], cols[3], 1.0, 2)
        burst(c, g, f, h + 3, 77, 20, cols[:3], cols[3], 7061 + i, arm=11, count=9, reach=10)
    burst(c, g, f, land, x, y, VIO, L['violet'], 7065, arm=15, count=12, reach=18); finish(c, g, t, 7066, VIO[0], GOLD[0], L['violet']); return c, g


# ---------------------------------------------------------------------------------------- Relojería
def letter(c, g, x, y, s=1.0, ang=0.0, lit=0.0):
    co, si = math.cos(ang), math.sin(ang); dx, dy = (c.x - x) / s, (c.y - y) / s; lx, ly = dx * co + dy * si, -dx * si + dy * co; m = (np.abs(lx) <= 8) & (np.abs(ly) <= 5.5)
    c.put(outline_mask(m), K['ink']); c.put(m, SHEET[1]); c.put(m & (ly < 5 - np.abs(lx) * 1.15), SHEET[0]); c.put(m & (np.abs(ly - (1.6 - np.abs(lx) * 0.85 + 0)) < 0.6) & (ly < 2), SHEET[3]); w = np.hypot(lx, ly - 1) <= 2.0; c.put(w, KW['crim3']); c.put(np.hypot(lx + 0.5, ly - 0.5) <= 0.8, KW['crim5']); g.add(m, LG['gold'], 0.15 + 0.7 * lit)


def carta_al_futuro_frame(f):
    t = f / FRAMES; c, g = blank(); nebula(c, g, t); x, y = 44.0, 31.0; turns = 2 * ease_in_out(min(1.0, max(0.0, (f - 5) / 9.0))); clock(c, g, x, y, 20, turns, turns / 6.0, ((2 / 6.0, CYA, L['cyan'], 1.0 if f >= 14 else 0.0),), 0.3)
    if f <= 6:
        u = ease_in_out(f / 6.0); letter(c, g, lerp(6, x, u), lerp(20, y, u) - math.sin(u * math.pi) * 9, 1.2 - 0.75 * u, -0.25 + u, 0.4)
    if 5 <= f <= 9:
        for i in range(3):
            ring(c, g, x, y, 4 + (f - 5) * 3 + i * 3, VIO[0], L['violet'], 0.8 - 0.2 * i, 0.8)
    a = f - 14
    if a >= 0:                                                         # it arrives, full
        u = ease_out(min(1.0, a / 5.0)); fade = f < 23
        for i, (dx, dy) in enumerate(((-24, -13), (24, -13))):
            mana_drop(c, g, x + dx * u, y + dy * u, 2.0, 1.4) if fade else None
        for i, (dx, dy) in enumerate(((-28, 13), (28, 13))):
            type_card(c, g, x + dx * u, y + dy * u, 'skill', size=1.0 + 0.2 * u, glow=0.6) if fade else None
        letter(c, g, x, y, 0.5 + 0.7 * u, 0.0, 1.0) if a < 7 else None
    burst(c, g, f, 14, x, y, GOLD, LG['gold'], 7071, arm=20, count=20, reach=28, gravity=0.0); finish(c, g, t, 7072, CYA[0], VIO[0], L['cyan']); return c, g


def escudo_de_manana_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); day = 0 if f < 6 else 1 if f < 14 else 2; spots = leaf(c, g, 44, 33, 31, 25, (3, 1), lit=(day,) if f < 23 else ())
    for i, (h, sx) in enumerate(((6, spots[1]), (14, spots[2]))):
        a = f - h
        if a >= 0 and f < 23:
            u = ease_out(min(1.0, a / 4.0)); shield(c, g, sx[0], sx[1] + 9 * (1 - u) + 1, W=8.2 * (0.4 + 0.6 * u), H=22.0 * (0.4 + 0.6 * u), flash=max(0.0, 1 - a / 3.0)); ward_n(c, g, sx[0], sx[1], 9 + 3 * u, a=0.9 * (1 - min(1.0, a / 9.0)))
        burst(c, g, f, h, sx[0], sx[1], BLUE, LB, 7081 + i, arm=14, count=14, reach=14)
    sx = spots[0]; m = c.disc(sx[0], sx[1], 5.2); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); c.put(c.disc(sx[0] - 1.2, sx[1] - 1.2, 2.6), GOLD[0]); g.add(m, LG['gold'], 0.4)
    for k in range(8):
        aa = k * math.pi / 4 + t * math.pi / 2; l = c.line(sx[0] + math.cos(aa) * 7, sx[1] + math.sin(aa) * 7, sx[0] + math.cos(aa) * 9, sx[1] + math.sin(aa) * 9); c.put(l, KW['crim4'])
    finish(c, g, t, 7083, BLUE[0], GOLD[0], LB); return c, g


def meteoro_perezoso_frame(f):
    t = f / FRAMES; c, g = blank(); night_badlands(c, g, t); steps = ((20, 9), (31, 16), (42, 23)); fall = 17
    for i, (sx, sy) in enumerate(((56, 53), (71, 55), (82, 52))):
        foe_sigil(c, g, sx, sy, t + i * 0.2, r=5.0, hit=f - 20 if f >= 20 else -99)
    if f < fall:                                                       # one nap on each step
        i = min(2, f // 6); q = f % 6; p0 = steps[max(0, i - 1)] if i else (12, 3); u = ease_in_out(min(1.0, q / 2.0)); x, y = lerp(p0[0], steps[i][0], u), lerp(p0[1], steps[i][1], u) + 0.8 * math.sin(f * 1.05); r = 9.0; woke = f >= 15
        for j in range(5):
            m = c.disc(x - 3 - j * 2.6, y - 4 - j * 1.8, 5.5 - j); c.put(m, KG['fire1'] if j > 1 else KG['fire2'], 0.75 - 0.12 * j); g.add(m, LG['gold'], 0.25)
        b = c.disc(x, y, r); c.put(outline_mask(b), K['ink']); c.put(b, hexc('#4a2c3a')); c.put(b & (c.x + c.y < x + y - 3), hexc('#7e4a4e')); c.put(b & (np.hypot(c.x - x - 3, c.y - y + 5) < 2) | (np.hypot(c.x - x + 6, c.y - y - 4) < 1.6), hexc('#2c1826')); c.put(b & ~erode(b) & (c.x + c.y > x + y), KG['fire3']); g.add(b & ~erode(b), LG['gold'], 0.6)
        for s in (-1, 1):                                              # it can hardly keep its eyes open
            ex = x + s * 3.4 + 0.6; w = c.disc(ex, y, 2.1); c.put(w, K['white'] if woke else hexc('#2c1826')); (c.put(c.disc(ex + 0.5, y + 0.4, 1.0), K['ink']) if woke else c.put(c.rect(int(ex) - 2, int(y), int(ex) + 1, int(y)), KG['fire5']))
        c.put(c.disc(x + 0.6, y + 4.6, 1.8 if woke else 0.7), K['ink'])
        if not woke:
            for j in range(2):
                zf = (f + j * 3) % 6; zx, zy = x + 11 + zf * 1.2, y - 7 - zf * 1.4; z = c.rect(int(zx), int(zy), int(zx) + 3, int(zy)) | c.line(zx + 3, zy, zx, zy + 3) | c.rect(int(zx), int(zy) + 3, int(zx) + 3, int(zy) + 3); c.put(dilate(z) & ~z, K['ink'], 1 - zf / 7.0); c.put(z, CYA[0], 1 - zf / 7.0)
    elif f < 20:
        u = (f - fall + 1) / 3.0; meteor(c, g, lerp(44, 69, u), lerp(24, 53, u), 0.65, 0.76, 34, 8.0, t)
    if f >= 20:
        a = f - 20; fire_burst(c, g, 69, 52, a, r=15.0, seed=5); shake(c, g, (1, -1, 1, 0)[a], (1, -1, 0, 0)[a])
    burst(c, g, f, 20, 69, 51, WARM, LG['gold'], 7091, arm=26, count=30, reach=36, gravity=0.12)
    for i in range(3):
        on = f // 6 >= i or f >= fall; m = c.disc(6 + i * 6, 58, 1.8); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[0] if on else GOLD[2], 1.0 if on else 0.4); g.add(m, LG['gold'], 0.8 if on else 0.0)
    finish(c, g, t, 7092, WARM[1], KW['crim4'], LG['gold']); return c, g


def adelantar_el_reloj_frame(f):
    t = f / FRAMES; c, g = blank(); clock_tower(c, g, t); x, y = 44.0, 32.0; hits = (6, 14); jumps = [0.0] * 1; m0 = 0.0
    for h in hits:
        m0 += 0.25 * ease_out(min(1.0, max(0.0, (f - h + 2) / 2.0)))
    m0 += 0.5 * ease_in_out(max(0.0, (f - 19) / 5.0)); marks = ((0.25, BLUE, LB, 1.0 if 6 <= f < 20 else 0.0), (0.5, WARM, LG['gold'], 1.0 if 14 <= f < 21 else 0.0), (0.75, VIO, L['violet'], 0.0)); clock(c, g, x, y, 24, m0, 0.9 + m0 / 12, marks, 0.3)
    for h in hits:                                                     # somebody pushes the hand
        a = f - h + 2
        if 0 <= a <= 4:
            a1 = (m0 - 0.02) * 2 * math.pi - math.pi / 2
            for j in range(9):
                b = a1 - j * 0.17; m = c.disc(x + math.cos(b) * 14, y + math.sin(b) * 14, 2.6 - j * 0.24); c.put(m, GOLD[0], (1 - j / 10.0) * (1 - a / 5.0)); g.add(m, LG['gold'], (1 - j / 10.0) * (1 - a / 5.0))
    burst(c, g, f, 6, x + 23, y, BLUE, LB, 7101, arm=17, count=16, reach=18); burst(c, g, f, 14, x, y + 22, WARM, LG['gold'], 7102, arm=20, count=20, reach=22)
    if 7 <= f <= 12:
        ward_n(c, g, 78, 32, 9, a=1 - (f - 7) / 6.0)
    finish(c, g, t, 7103, GOLD[0], VIO[0], LG['gold']); return c, g


def pin(c, g, x, y, cols, light, s=1.0, a=1.0):
    st = c.line(x, y, x + 1, y + 5 * s); c.put(st, SILVER[1], a); m = c.disc(x, y, 3.0 * s); c.put(outline_mask(m), K['ink'], a); c.put(m, cols[1], a); c.put(c.disc(x - 0.9 * s, y - 0.9 * s, 1.2 * s), cols[0], a); g.add(m, light, 0.22 * a)


def cita_doble_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); cut = 7; u = 0.0 if f < cut else ease_out(min(1.0, (f - cut + 1) / 5.0)) if f < 20 else 1 - ease_in_out((f - 19) / 5.0); d = 21 * u; sets = ((1, BLUE, LB), (4, WARM, LG['gold']), (6, VIO, L['violet']))
    for s in ((-1, 1) if u > 0.02 else (1,)):
        spots = leaf(c, g, 44 + s * d, 32, 19, 23, (3, 3), ang=s * 0.05 * u)
        for i, (n, cols, light) in enumerate(sets):
            pin(c, g, spots[n][0], spots[n][1] - 2, cols, light, 1.0 + (0.5 if cut <= f <= cut + 2 else 0))
    if u > 0.02:
        for i, (n, cols, light) in enumerate(sets):                    # one thread between each date and its double
            a0, b0 = (44 - d - 12 + (n % 3) * 12, 18 + (n // 3) * 13), (44 + d - 12 + (n % 3) * 12, 18 + (n // 3) * 13); l = c.line(*a0, *b0); m = l & (((c.x + f * 2) % 5) < 2.5); c.put(m, cols[0], 0.9 * u); g.add(m, light, 0.6 * u)
    a = f - cut
    if -1 <= a <= 2:
        s = c.rect(43, 4, 44, 60); c.put(s, K['white'], 1 - abs(a) / 3.0); g.add(dilate(dilate(s)), LG['gold'], 1.4 * (1 - abs(a) / 3.0))
    burst(c, g, f, cut, 44, 32, GOLD, LG['gold'], 7111, arm=22, count=22, reach=30, gravity=0.0)
    for i, (n, cols, light) in enumerate(sets):
        for s in (-1, 1):
            flash_star(c, g, f, 12 + i * 2, 44 + s * d - 12 + (n % 3) * 12, 17 + (n // 3) * 13, 9, cols, light, 1.2)
    finish(c, g, t, 7112, GOLD[0], VIO[0], LG['gold']); return c, g


def el_dia_senalado_frame(f):
    t = f / FRAMES; c, g = blank(); mountain_top(c, g, t); spots = leaf(c, g, 44, 35, 25, 25, (3, 3), lit=(4,), ringed=4); x, y = spots[4]; hit = 9; ang0 = ((-40, -24), (40, -26), (2, -44))
    for i, (dx, dy) in enumerate(ang0):
        cols, light = ((BLUE, LB), (WARM, LG['gold']), (VIO, L['violet']))[i]
        if f < hit:
            for j in range(9):
                v = max(0.0, (f + 1 - j * 0.45) / float(hit)) ** 1.5; m = c.disc(x + dx * (1 - v), y + dy * (1 - v), 3.2 - j * 0.3); c.put(m, cols[0] if j == 0 else cols[1], 1 - j / 11.0); g.add(m, light, 1 - j / 10.0)
    for r in range(3):                                                 # three times three
        for i in range(3):
            cols, light = ((BLUE, LB), (WARM, LG['gold']), (VIO, L['violet']))[(i + r) % 3]; h = hit + r * 4; a = i * 2 * math.pi / 3 + r * 0.7 - math.pi / 2; px, py = x + math.cos(a) * (5 + 11 * r), y + math.sin(a) * (4 + 8 * r); flash_star(c, g, f, h, px, py, 13 + 2 * r, cols, light, 1.5); sparks(c, g, f, h, px, py, 7121 + r * 3 + i, 10, (0.9, 2.4), 6, cols, light, gravity=0.04)
        burst(c, g, f, hit + r * 4, x, y, GOLD, LG['gold'], 7131 + r, arm=16 + 7 * r, count=10, reach=18 + 13 * r, gravity=0.0)
    pulse = 0.5 + 0.5 * math.sin(t * 6 * math.pi); ring(c, g, x, y, 9 + 2 * pulse, GOLD[0], LG['gold'], 0.8, 0.8, 0.8); finish(c, g, t, 7135, GOLD[0], VIO[0], LG['gold'])
    if f in (hit, hit + 4, hit + 8):
        shake(c, g, 1, 0)
    return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v)}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
