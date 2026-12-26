"""Animated pixel-art illustrations for the second lot of cards made to break the game (Domain BreakerContent; 88x64, 24 frames at 12 fps, seamless loop), first part:
the Multi, and the props the other breaker_art modules share. Same vocabulary as the rest (docs/art-style.md): no figure, each picture is the rule drawn whole on every loop.
The Multi is always the same thing: a gold × with a crimson heart, and its number beside it (`times`, `multi`).
  diapason              Diapasón (+1 Multi): a tuning fork is struck and its waves make the × grow by one.
  crescendo             Crescendo (golpe; +1 Multi por cada Ataque del turno): three cuts, each one longer, and three bars that climb.
  al_cuadrado           Al Cuadrado (tu Multi por sí mismo): a row of five tiles becomes a square of twenty-five.
  nota_sostenida        Nota Sostenida (solo pierde la mitad): a note held over its staff; the column beside it only falls half way.
  todo_cuenta           Todo Cuenta (tu Multi en todo): the × sends a ray to a shield, a heart, a drop of poison, a flame, a helm and a coin.
  palanca               Palanca (+1 Multi por cada 5 de Fuerza): Fuerza falls on the end of a plank and the heavy × at the other end flies up.
  ultimo_asalto         Último Asalto (+1 Multi por la vida que falta): the emptier the heart, the more × burn; then the sword falls.
  ecuacion              Ecuación (gasta tu maná): the crystals go into the sum on a slate, and the result lights up.
  reaccion_en_cadena    Reacción en Cadena (cada reacción, Multi ×1,5): six bursts go off round a ring, one lighting the next, and the × swells.
  compas                Compás (cada Combo, +1 Multi): a metronome beats; on each beat the sign of the Combo lights and the number climbs.
  remate                Remate (el Multi cuenta dos veces): two cuts cross on the sigil, and the cross they leave is an ×.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask, star4
from mage_art import sparks
from warrior_art import shake, rising_chevrons
from rogue_pool_art import mana_drop, converge, dagger
from rogue_pool_art_3 import slash_line
from rogue_pool_art_5 import combo_sign, ballroom, fencing_hall
from warrior_pool_art import foe_sigil, life_heart, sword, shield, blood_drop, floor_slabs, KW, LW
from warrior_pool_art_2 import helm, arena_night
from warrior_pool_art_3 import red_chapel, order_hall, quarry
from mage_pool_art import KG, LG, lerp, smoke, elem_glyph, arcane_hall, wizard_tower, fire_burst, ELEM
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB, CRIM_PAL, GOLD_PAL
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from combo_art_2 import KINDS, PINK, FIRE
from combo_art_3 import face_coin
from strategy_art_2 import DIGITS, digits, slate

HOT = (hexc('#fff6d8'), hexc('#ffc24a'), hexc('#c8322e'), hexc('#5e1018'))
TOX = (KG['pois3'], KG['pois2'], KG['pois1']) if 'pois1' in KG else (hexc('#d8ff9a'), hexc('#8fe04a'), hexc('#2f7a2a'))
LT = np.array([0.5, 1.0, 0.35, 1])


def box(c, x0, y0, x1, y1):
    """Canvas.rect for coordinates that are not whole."""
    return c.rect(int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1)))


def times(c, g, x, y, s=1.0, lit=0.6, ang=0.0, a=1.0, cold=False):
    """The Multi: a stout × of gold with a crimson heart, `s` = 1 is about 11 px across."""
    dx, dy = c.x - x, c.y - y; co, si = math.cos(ang), math.sin(ang); lx, ly = (dx * co + dy * si) / s, (-dx * si + dy * co) / s; u, v = (lx + ly) * 0.7071, (lx - ly) * 0.7071
    m = ((np.abs(u) <= 7.2) & (np.abs(v) <= 1.75)) | ((np.abs(v) <= 7.2) & (np.abs(u) <= 1.75)); i = ((np.abs(u) <= 5.9) & (np.abs(v) <= 0.62)) | ((np.abs(v) <= 5.9) & (np.abs(u) <= 0.62))
    e = dilate(m); c.put(dilate(e) & ~e, K['ink'], a); c.put(e & ~m, HOT[3] if not cold else STONE[0], a); c.put(m, HOT[1] if not cold else STONE[2], a); c.put(m & (lx + ly * 1.4 < 0), HOT[0] if not cold else STONE[3], a); c.put(i, HOT[2] if not cold else STONE[1], a)
    if lit > 0 and not cold:
        c.put(i & (np.hypot(lx, ly) < 2.6), HOT[0], a * min(1.0, lit)); g.add(m, LG['gold'], 0.22 * lit * a); g.add(i, LW['crimson'], 0.7 * lit * a)
    return m


def number(c, g, text, x, y, s=2, lit=0.5, cols=None, a=1.0):
    """A number in gold: 3x5 dots of `s` pixels."""
    m = digits(c, text, x, y, s); o = dilate(dilate(m)) if s > 1 else dilate(m); cols = cols or HOT; c.put(o & ~m, K['ink'], a); c.put(dilate(m) & ~m, cols[3] if len(cols) > 3 else K['ink'], a); c.put(m, cols[1], a); c.put(m & ~shift(m, 0, 1), cols[0], a); g.add(m, LG['gold'], 0.45 * lit * a)
    return m


def multi(c, g, n, x, y, s=2, lit=0.6, pop=0.0):
    """×n: the sign and its number; pop 0..1 = it has just grown."""
    w = (len(str(n)) * 4 - 1) * s; k = 1 + 0.35 * pop; times(c, g, x - w / 2.0 - 1.5 * s, y, 0.42 * s * k, lit + pop); number(c, g, str(n), x + 4.2 * s, y, s, lit + pop)
    if pop > 0:
        ring(c, g, x, y, 8 * s * (1.4 - pop), HOT[0], LG['gold'], pop, 1.0)


def pop_of(f, born, life=5):
    """1 on the frame something grows, fading to 0."""
    a = (f - born) % FRAMES; return max(0.0, 1 - a / float(life)) if a < life else 0.0


def grow(a, life=3.0, back=1.7):
    """0..1 with a little overshoot: something that jumps out."""
    u = min(1.0, max(0.0, a / float(life))); return 1 + (back + 1) * (u - 1) ** 3 + back * (u - 1) ** 2 if u > 0 else 0.0


def night(c, g, t, top='#0b0817', mid='#1b1436', low='#2a1a3e', floor='#120d1c', y=50):
    """A plain dark room: a gradient in dithered steps and a floor."""
    for i, (y0, y1, col) in enumerate(((0, y * 0.45, top), (y * 0.45, y * 0.8, mid), (y * 0.8, y, low))):
        c.put((c.y >= y0) & (c.y < y1), hexc(col)); c.put((c.y >= y1 - 5) & (c.y < y1) & (((c.x + c.y) % 2) < 1), hexc((mid, low, low)[i]))
    c.put(c.y >= y, hexc(floor)); c.put((c.y >= y) & (c.y < y + 1), hexc(low)); c.put((c.y > y) & (((c.y - y) % 5) < 1), hexc(top))


# ---------------------------------------------------------------------------------------- Diapasón
def diapason_frame(f):
    t = f / FRAMES; c, g = blank(); ballroom(c, g, t); hit = 6; a = f - hit; x = 27; live = max(0.0, 1 - a / 15.0) if a >= 0 else max(0.0, 0.25 - f * 0.05); wob = math.sin(a * 2.4) * 2.2 * live
    for k in range(4):
        u = (a - k * 3) / 11.0
        if 0 < u < 1:
            r = 5 + 52 * u; m = (np.abs(np.hypot(c.x - x, (c.y - 22) * 1.15) - r) <= 0.8) & (c.x > x + 4) & (np.abs(c.y - 22) < 6 + r * 0.55); c.put(m, CYA[0] if k == 0 else CYA[1], 1 - u); g.add(m, L['cyan'], 0.9 * (1 - u))
    st = box(c, x - 1, 40, x + 1, 55) | c.disc(x, 56.5, 2.6); yk = (np.abs(np.hypot(c.x - x, c.y - 34) - 7.5) <= 1.7) & (c.y >= 34); top = np.clip((34 - c.y) / 26.0, 0, 1)
    pr = (c.y >= 7) & (c.y <= 34) & ((np.abs(c.x - (x - 7.5 - wob * top)) <= 1.7) | (np.abs(c.x - (x + 7.5 + wob * top)) <= 1.7)); m = st | yk | pr | box(c, x - 1, 38, x + 1, 42)
    c.put(outline_mask(m), K['ink']); c.put(m, K['steel2']); c.put(m & ~shift(m, 1, 0), K['steel4']); c.put(m & ~shift(m, -1, 0), K['steel0']); c.put(st & (c.y > 46), GOLD[1]); c.put(st & (c.y > 46) & (c.x < x), GOLD[0]); g.add(pr, L['cyan'], 0.5 * live)
    if f < hit:                                                       # a little hammer comes in and strikes
        u = ease_in_out(f / float(hit)) if f > 1 else 0.0; hx, hy = lerp(4, x - 13, u), lerp(4, 13, u); h = c.line(hx - 9, hy - 7, hx, hy); hd = c.disc(hx, hy, 2.8); c.put(dilate(h) | outline_mask(hd), K['ink']); c.put(h, hexc('#8a5636')); c.put(hd, hexc('#c42c38')); c.put(c.disc(hx - 1, hy - 1, 1), hexc('#ff9a8a'))
    burst(c, g, f, hit, x - 9, 13, CYA, L['cyan'], 9001, arm=8, count=9, reach=9); n = 2 if hit + 6 <= f < 23 else 1; pop = pop_of(f, hit + 6); multi(c, g, n, 63, 24, 3, 0.35 + 0.25 * live, pop)
    if n == 2:
        sparks(c, g, f, hit + 6, 63, 24, 9002, 12, (0.7, 2.2), 7, HOT, LG['gold'], gravity=0.03)
    finish(c, g, t, 9003, CYA[1], GOLD[0], L['cyan']); return c, g


# ---------------------------------------------------------------------------------------- Crescendo
def crescendo_frame(f):
    t = f / FRAMES; c, g = blank(); arena_night(c, g, t); hits = (4, 9, 14); fx, fy = 62.0, 25.0; hit = last_hit(f, hits); foe_sigil(c, g, fx, fy, t, r=11.0, hit=hit)
    for i, h in enumerate(hits):
        a = f - h; s = 1 + i * 0.75
        if 0 <= a <= 5:
            slash_line(c, g, fx - 1, fy, (-0.75, 0.7, -0.55)[i], 13 * s, (1.8 + 1.4 * i) * (1 - a / 6.0), (GOLD_PAL if i == 2 else CRIM_PAL), LG['gold'] if i == 2 else LW['crimson'], 1 - a / 7.0)
        burst(c, g, f, h, fx, fy, HOT if i == 2 else CRIM, LG['gold'] if i == 2 else LW['crimson'], 9011 + i, arm=8 + 6 * i, count=8 + 5 * i, reach=9 + 7 * i)
    for i in range(6):                                                 # the bars climb with it
        need = (i // 2); on = f >= hits[need] and f < 22; h = 6 + i * 5; x = 5 + i * 5; y0 = 57 - (h * (grow(f - hits[need] - (i % 2), 3) if on else 0.32)); m = box(c, x, y0, x + 3, 57); c.put(outline_mask(m), K['ink']); c.put(m, HOT[1] if on and i > 3 else HOT[2] if on else STONE[1]); c.put(m & (c.x < x + 1), HOT[0] if on else STONE[2])
        if on:
            g.add(m, LG['gold'], 0.35)
    n = sum(f >= h for h in hits) if f < 22 else 0; multi(c, g, 1 + n, 21, 13, 2, 0.4, max(pop_of(f, h) for h in hits)); shake(c, g, 1 if f == 14 else -1 if f == 15 else 0, 0); finish(c, g, t, 9015, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Al Cuadrado
def al_cuadrado_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t, 0.6); x0, y0, p = 30, 6, 10; flash = 14
    for r in range(5):
        for k in range(5):
            born = k if r == 0 else 6 + (r - 1) * 2 + k * 0.4; a = f - born; on = a >= 0 and f < 22; u = grow(a, 3) if on else 0.0
            if u <= 0.05:
                m = (np.abs(c.x - (x0 + k * p)) <= 3.4) & (np.abs(c.y - (y0 + 5 + r * p)) <= 3.4); m &= ~erode(m); c.put(m & (((c.x + c.y) % 2) < 1), K['violet1'], 0.7); continue
            cx, cy = x0 + k * p, y0 + 5 + r * p; h = 4.0 * min(1.15, u); m = (np.abs(c.x - cx) <= h) & (np.abs(c.y - cy) <= h); hot = max(0.0, 1 - a / 5.0); fl = max(0.0, 1 - abs(f - flash - 1) / 3.0)
            c.put(outline_mask(m), K['ink']); c.put(m, HOT[2] if r else HOT[1]); c.put(m & (c.x + c.y < cx + cy - 2), HOT[1] if r else HOT[0]); c.put(m & (np.abs(np.abs(c.x - cx) - np.abs(c.y - cy)) < 0.8) & (np.abs(c.x - cx) < 2.6), HOT[0]); g.add(m, LG['gold'], 0.16 + 0.5 * hot + 0.55 * fl)
    big = flash <= f < 22; sq = (np.abs(c.x - 50) <= 26) & (np.abs(c.y - 31) <= 26)
    if big:
        e = dilate(dilate(sq)) & ~dilate(sq); a = f - flash; c.put(e, HOT[0], 1 - a / 9.0); g.add(e, LG['gold'], 1.2 * (1 - a / 9.0))
    burst(c, g, f, flash, 50, 31, HOT, LG['gold'], 9021, arm=26, count=26, reach=34); pop = pop_of(f, flash) if big else pop_of(f, 1, 3) * 0.4; number(c, g, '25' if big else '5', 12, 30, 3 if not big else 2, 0.5 + pop); times(c, g, 12, 14, 0.8 + 0.4 * pop, 0.6 + pop)
    finish(c, g, t, 9022, GOLD[0], VIO[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Nota Sostenida
def nota_sostenida_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); wv = 2 * math.pi * t
    for i in range(5):
        y = 20 + i * 5 + 1.6 * np.sin(c.x * 0.09 + wv) + 0.8 * np.sin(c.x * 0.2 - wv); m = (np.abs(c.y - y) <= 0.55) & (c.x < 66); c.put(m, GOLD[1], 0.85); g.add(m, LG['gold'], 0.18)
    bob = math.sin(wv) * 1.2; x, y = 34.0, 36.0 + bob; hd = (((c.x - x) * 0.94 + (c.y - y) * 0.34) / 7.0) ** 2 + ((-(c.x - x) * 0.34 + (c.y - y) * 0.94) / 4.8) ** 2 <= 1; st = box(c, x + 5, y - 28, x + 7, y - 1); fl = c.poly([(x + 7, y - 28), (x + 16, y - 18), (x + 14, y - 8), (x + 12, y - 15), (x + 7, y - 19)]); m = hd | st | fl
    aura = 0.5 + 0.5 * math.sin(wv * 2); c.put(outline_mask(m), K['ink']); c.put(m, HOT[1]); c.put(m & (c.x + c.y * 0.6 < x + y * 0.6 - 2), HOT[0]); c.put(hd & ((c.y - y) > 1.5), GOLD[2]); g.add(m, LG['gold'], 0.45 + 0.3 * aura)
    for k in range(3):                                                 # it keeps sounding
        r = 9 + ((t * 2 + k / 3.0) % 1) * 20; ring(c, g, x, y, r, HOT[0], LG['gold'], 0.8 * (1 - (r - 9) / 20.0), 0.7, 0.8)
    full = 40.0; h = full if f < 9 else lerp(full, full / 2, ease_in_out(min(1.0, (f - 9) / 5.0))) if f < 18 else lerp(full / 2, full, ease_out(min(1.0, (f - 18) / 5.0))); bx = 76; fr = box(c, bx - 5, 12, bx + 5, 55); c.put(outline_mask(fr), K['ink']); c.put(fr, STONE[0]); c.put(fr & ~erode(fr), GOLD[2]); m = box(c, bx - 3, 54 - h, bx + 3, 53); c.put(m, HOT[2]); c.put(m & (c.x < bx - 1), HOT[1]); c.put(m & (c.y < 55 - h + 1), HOT[0]); g.add(m, LG['gold'], 0.4)
    hl = box(c, bx - 8, 33, bx + 8, 33); c.put(hl, HOT[0]); g.add(hl, LG['gold'], 0.9 if 12 <= f <= 17 else 0.3); times(c, g, bx, 6, 0.62, 0.7); finish(c, g, t, 9031, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Todo Cuenta
def todo_cuenta_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); x, y = 44, 31; spots = [(14, 13), (74, 13), (80, 38), (62, 56), (26, 56), (8, 38)]
    ring(c, g, x, y, 16 + math.sin(t * 2 * math.pi), HOT[1], LG['gold'], 0.8, 0.7)
    for i, (sx, sy) in enumerate(spots):
        h = 3 + i * 3; a = f - h; on = 0 <= a and f < 23; k = 1.25 if 0 <= a <= 2 else 1.0
        if -2 <= a <= 3:
            u = min(1.0, (a + 3) / 3.0); beam(c, g, x + (sx - x) * 0.25, y + (sy - y) * 0.25, lerp(x, sx, u), lerp(y, sy, u), HOT[:3], LG['gold'], 1 - max(0, a) / 4.0, 1)
        if on:
            m = c.disc(sx, sy, 9); g.add(m, LG['gold'], 0.10); ring(c, g, sx, sy, 9, HOT[1], LG['gold'], 0.55, 0.6)
        if i == 0:
            shield(c, g, sx, sy, W=6.0 * k, H=14.0 * k, gem_gain=0.8)
        elif i == 1:
            life_heart(c, g, sx, sy, 0.95 * k, 1.0)
        elif i == 2:
            blood = c.disc(sx, sy + 1.5, 4.4 * k) | ((c.y < sy + 1) & (c.y > sy - 7 * k) & (np.abs(c.x - sx) < (c.y - sy + 7 * k) * 0.5)); c.put(outline_mask(blood), K['ink']); c.put(blood, TOX[1]); c.put(blood & (c.x + c.y < sx + sy - 1), TOX[0]); g.add(blood, LT, 0.35)
        elif i == 3:
            elem_glyph(c, g, sx, sy, 'fire', 1.5 * k)
        elif i == 4:
            helm(c, g, sx, sy, 0.5, s=0.52 * k)
        else:
            face_coin(c, g, sx, sy, t * 2 * math.pi, 5.2 * k, True, 0.4)
        burst(c, g, f, h, sx, sy, HOT, LG['gold'], 9041 + i, arm=9, count=6, reach=8)
    times(c, g, x, y, 1.6 + 0.12 * math.sin(t * 6 * math.pi), 0.9); finish(c, g, t, 9048, GOLD[0], VIO[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Palanca
def palanca_frame(f):
    t = f / FRAMES; c, g = blank(); quarry(c, g, t); hit = 8; a = f - hit; tilt = 0.30 if a < 0 else lerp(0.30, -0.34, min(1.0, (a + 1) / 2.0)) if a < 9 else lerp(-0.34, 0.30, ease_in_out((a - 9) / 7.0)); px, py = 47.0, 47.0
    fu = c.poly([(px, py), (px + 8, 58), (px - 8, 58)]); c.put(outline_mask(fu), K['ink']); c.put(fu, STONE[1]); c.put(fu & (c.x < px), STONE[2])
    co, si = math.cos(tilt), math.sin(tilt); u = (c.x - px) * co - (c.y - py) * si; v = (c.x - px) * si + (c.y - py) * co; pl = (np.abs(u) <= 34) & (np.abs(v + 1.5) <= 1.7); c.put(outline_mask(pl), K['ink']); c.put(pl, hexc('#8a5636')); c.put(pl & (v < -1.5), hexc('#c48a52')); c.put(pl & (np.abs((u + 40) % 11) < 1), hexc('#5a3420'))
    lx, ly = px - 29 * co, py + 29 * si * 1.0 - 4; rx, ry = px + 27 * co, py - 27 * si * 1.0 - 4
    if f < hit:                                                        # a weight of pure Strength
        y = lerp(-8, ly - 5, min(1.0, f / float(hit)) ** 2)
    else:
        y = ly - 5
    if f < 19:
        w = c.poly([(lx - 7, y + 7), (lx + 7, y + 7), (lx + 5, y - 5), (lx - 5, y - 5)]); c.put(outline_mask(w), K['ink']); c.put(w, KG['crim2']); c.put(w & (c.x + c.y < lx + y), KG['crim3']); ch = np.zeros_like(w)
        for k in (0, 4):
            ch |= c.line(lx - 3, y + 3 - k, lx, y - k) | c.line(lx, y - k, lx + 3, y + 3 - k)
        c.put(ch, KG['crim5']); g.add(ch, LW['crimson'], 1.0)
    fly = 0.0 if a < 1 or a > 14 else math.sin(min(1.0, a / 13.0) * math.pi) * 24; pop = max(0.0, 1 - abs(a - 6) / 5.0) if a >= 0 else 0.0; times(c, g, rx, ry - 5 - fly, 1.25 + 0.5 * pop, 0.4 + pop, ang=0.35 * math.sin(a * 0.4) * (fly > 0))
    burst(c, g, f, hit, lx, ly + 2, CRIM, LW['crimson'], 9051, arm=12, count=12, reach=12); rising_chevrons(c, g, f, 72, 34, hit + 2, 9, HOT[0], LG['gold'], 3); shake(c, g, 0, 1 if f == hit else -1 if f == hit + 1 else 0); finish(c, g, t, 9052, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Último Asalto
def ultimo_asalto_frame(f):
    t = f / FRAMES; c, g = blank(); red_chapel(c, g, t); hit = 13; beat = 1.0 if f % 6 in (0, 1) else 0.0; low = lerp(0.8, 0.12, min(1.0, f / 7.0)) if f < 20 else lerp(0.12, 0.8, (f - 20) / 4.0); fx, fy = 64.0, 34.0; foe_sigil(c, g, fx, fy, t, r=11.0, hit=f - hit)
    life_heart(c, g, 17, 41, 1.75, low, crack=min(1.0, f / 7.0) if f < 20 else 0.3, beat=beat)
    for i in range(5):
        on = 2 + i * 1.6 <= f < 21; times(c, g, 8 + i * 9.5, 11 + (i % 2) * 2, 0.6 if on else 0.45, 0.9, cold=not on); burst(c, g, f, int(round(2 + i * 1.6)), 8 + i * 9.5, 11, HOT, LG['gold'], 9061 + i, arm=5, count=4, reach=5)
    a = f - hit; ang = -1.9 if a < -3 else lerp(-1.9, -2.3, (a + 4) / 3.0) if a < 0 else lerp(-2.3, 0.55, min(1.0, (a + 1) / 2.0)); gx, gy = (38, 48) if a < 0 else (36, 24)
    if a < 6:
        sword(c, g, gx, gy, ang, t, blade=33.0, s=1.05, fury=1.0)
    if 0 <= a <= 6:
        slash_line(c, g, fx, fy, 0.62, 40, 7.5 * (1 - a / 7.0), CRIM_PAL, LW['crimson'], 1 - a / 8.0); slash_line(c, g, fx, fy, 0.62, 36, 3.0 * (1 - a / 7.0), GOLD_PAL, LG['gold'], 1 - a / 8.0)
    burst(c, g, f, hit, fx, fy, HOT, LG['gold'], 9069, arm=26, count=26, reach=26); shake(c, g, 2 if f == hit else -1 if f == hit + 1 else 0, 1 if f == hit else 0); finish(c, g, t, 9070, KG['crim4'], GOLD[0], LW['crimson']); return c, g


# ---------------------------------------------------------------------------------------- Ecuación
def ecuacion_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); slate(c, g, 49, 28, 33, 18); chalk = (hexc('#eef4ff'), hexc('#cfd8ee')); res = 13
    for i in range(5):                                                 # each crystal becomes a term of the sum
        h = 2 + i * 2; a = f - h; x0, y0 = 9 + (i % 2) * 5, 56 - i * 4; x1 = 24 + i * 12; y1 = 21
        if a < 0 or f >= 22:
            mana_drop(c, g, 9 + (i % 2) * 7, 52 - i * 7, 1.35)
        elif a < 3:
            u = (a + 0.5) / 3.0; mana_drop(c, g, lerp(9 + (i % 2) * 7, x1, u), lerp(52 - i * 7, y1, u) - math.sin(u * math.pi) * 8, 1.4)
        if h + 2 <= f < 22:
            m = digits(c, '1', x1, y1, 2); hot = max(0.0, 1 - (a - 2) / 4.0); c.put(m, CYA[0] if hot > 0.2 else chalk[0]); g.add(m, L['cyan'], 0.25 + 0.9 * hot)
            if i < 4:
                p = box(c, x1 + 5, y1, x1 + 7, y1) | box(c, x1 + 6, y1 - 1, x1 + 6, y1 + 1); c.put(p, chalk[1])
        burst(c, g, f, h + 3, x1, y1, CYA, L['cyan'], 9071 + i, arm=6, count=5, reach=6)
    ln = box(c, 20, 29, 78, 29) & (c.x < 20 + 58 * min(1.0, max(0.0, (f - 10) / 2.0)))
    if f < 22:
        c.put(ln, chalk[1])
    if res <= f < 22:
        multi(c, g, 12, 49, 37, 2, 0.5, pop_of(f, res)); sparks(c, g, f, res, 49, 37, 9078, 16, (0.8, 2.4), 7, HOT, LG['gold'], gravity=0.03)
    burst(c, g, f, res, 49, 37, HOT, LG['gold'], 9079, arm=16, count=14, reach=22); finish(c, g, t, 9080, CYA[1], GOLD[0], L['cyan']); return c, g


# ---------------------------------------------------------------------------------------- Reacción en Cadena
def reaccion_en_cadena_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); x, y, R = 44.0, 31.0, 23.0; pairs = (('fire', 'water'), ('fire', 'earth'), ('fire', 'air'), ('water', 'earth'), ('water', 'air'), ('earth', 'air')); lit = 0
    for i, (ka, kb) in enumerate(pairs):
        h = 1 + i * 3; a = f - h; an = -math.pi / 2 + i * math.pi / 3; px, py = x + math.cos(an) * R * 1.45, y + math.sin(an) * R; nx, ny = x + math.cos(an + math.pi / 3) * R * 1.45, y + math.sin(an + math.pi / 3) * R; lit += a >= 0
        l = c.line(px, py, nx, ny); on = a >= 1 and f < 22; c.put(dilate(l) & ~l, K['ink']); c.put(l, PINK[0] if on else PINK[2]); g.add(l, LG['pink'], 0.9 if on else 0.1)
        if 0 <= a <= 3:
            u = min(1.0, (a + 0.5) / 3.0); q = c.disc(lerp(px, nx, u), lerp(py, ny, u), 1.8); c.put(q, K['white']); g.add(q, LG['pink'], 1.6)
        if a < 0 or f >= 22:
            elem_glyph(c, g, px - 3, py, ka, 0.95); elem_glyph(c, g, px + 3, py, kb, 0.95)
        else:
            r = 6.5 if a < 2 else 4.6; m = c.disc(px, py, r); c.put(outline_mask(m), K['ink']); c.put(m, PINK[1]); c.put(c.disc(px, py, r - 2), PINK[0]); c.put(c.disc(px, py, r - 3.4), K['white']); g.add(m, LG['pink'], 0.55 + (0.8 if a < 3 else 0))
        burst(c, g, f, h, px, py, PINK, LG['pink'], 9081 + i, arm=12, count=10, reach=11)
    k = 0.55 + 0.27 * (lit if f < 22 else 0); times(c, g, x, y, k + 0.25 * max(pop_of(f, 1 + i * 3, 3) for i in range(6)), 0.4 + lit * 0.12); finish(c, g, t, 9088, PINK[1], GOLD[0], LG['pink']); return c, g


# ---------------------------------------------------------------------------------------- Compás
def compas_frame(f):
    t = f / FRAMES; c, g = blank(); ballroom(c, g, t); x = 21; sw = math.sin(t * 4 * math.pi) * 0.5; beats = (3, 9, 15, 21)
    m = c.poly([(x - 13, 57), (x + 13, 57), (x + 6, 13), (x - 6, 13)]); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#5a3420')); c.put(m & (c.x < x - 2), hexc('#8a5636')); i = c.poly([(x - 9, 50), (x + 9, 50), (x + 4, 18), (x - 4, 18)]); c.put(i, hexc('#1a1016')); c.put(box(c, x - 13, 51, x + 13, 57) & m, hexc('#7a4a2c')); c.put(box(c, x - 13, 51, x + 13, 51) & m, GOLD[1])
    for k in range(5):
        c.put(box(c, x - 1, 22 + k * 6, x + 1, 22 + k * 6), GOLD[2])
    ax, ay = x + math.sin(sw) * 38, 50 - math.cos(sw) * 38; l = c.line(x, 50, ax, ay); c.put(dilate(l) & ~l, K['ink']); c.put(l, GOLD[0]); wt = c.disc(lerp(x, ax, 0.68), lerp(50, ay, 0.68), 3.4); c.put(outline_mask(wt), K['ink']); c.put(wt, HOT[1]); c.put(wt & (c.x + c.y < lerp(x, ax, 0.68) + lerp(50, ay, 0.68) - 1), HOT[0]); g.add(wt, LG['gold'], 0.6)
    n = sum(f >= b for b in beats[:3]) if f < 21 else 0
    for i in range(3):
        b = beats[i]; on = f >= b and f < 21; k = 1.0 if on else 0.15; combo_sign(c, g, 49 + i * 14, 47, k, 1.0 + 0.35 * pop_of(f, b, 4) if on else 0.9)
        burst(c, g, f, b, 49 + i * 14, 47, (hexc('#d8ffe0'), hexc('#78e090'), hexc('#2a7a44')), LT, 9091 + i, arm=9, count=7, reach=9)
    multi(c, g, 1 + n, 62, 22, 3, 0.45, max(pop_of(f, b) for b in beats[:3])); finish(c, g, t, 9095, hexc('#78e090'), GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Remate
def remate_frame(f):
    t = f / FRAMES; c, g = blank(); fencing_hall(c, g, t); h1, h2 = 6, 11; x, y = 44.0, 32.0; foe_sigil(c, g, x, y, t, r=15.0, hit=last_hit(f, (h1, h2)))
    for i, h in enumerate((h1, h2)):
        a = f - h; ang = 0.72 if i == 0 else math.pi - 0.72; pal = GOLD_PAL
        if -4 <= a < 1:                                                # the dagger waits at the end of its cut
            u = min(1.0, max(0.0, (a + 1) / 1.0)); r = lerp(-34, 30, u); dagger(c, g, x + math.cos(ang) * r, y + math.sin(ang) * r, ang, 0.62, t)
        if a >= 0 and f < 22:
            k = max(0.45, 1 - a / 8.0) * (1 if f < 19 else (22 - f) / 3.0); slash_line(c, g, x, y, ang, 34, 5.5 * k + 1.0, pal, LG['gold'], min(1.0, k + 0.3)); slash_line(c, g, x, y, ang, 30, 1.8 * k, CRIM_PAL, LW['crimson'], min(1.0, k + 0.3))
        burst(c, g, f, h, x, y, HOT, LG['gold'], 9101 + i, arm=16 + 12 * i, count=14 + 14 * i, reach=18 + 14 * i)
    if h2 <= f < 22:
        times(c, g, x, y, 1.9 + 0.7 * pop_of(f, h2), 0.7 + pop_of(f, h2)); times(c, g, 13, 14, 0.7, 0.8)
    shake(c, g, 2 if f == h2 else -1 if f == h2 + 1 else 0, 1 if f in (h1, h2) else 0); finish(c, g, t, 9104, GOLD[0], VIO[1], LG['gold']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v)}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
