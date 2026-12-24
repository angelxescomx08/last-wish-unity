"""Animated pixel-art illustrations for the warrior's combo cards (Domain ComboContent; 88x64, 24 frames at 12 fps, seamless
loop) and the bits the other combo_art modules share. Same technique and vocabulary as her loot (docs/art-style.md): no figure, each
picture is the rule drawn whole on every loop; an enemy is its crimson sigil, her life is the crystal heart, block is blue light,
Fuerza is chevrons.
  aferrarse_a_la_vida     Aferrarse a la Vida (no bajas de 1): three blows empty the heart, a gold thread keeps the last spark.
  contrapeso              Contrapeso (Fuerza por escudo): the ward weighs down one pan of a scale and the sword rises in the other.
  dolor_compartido        Dolor Compartido (todos pierden el doble): the heart is cut and the cut runs along red threads to every sigil.
  hierro_en_bruto         Hierro en Bruto (cadena): the hammer beats a raw bar; with every blow the ghost of a sword shows in it.
  hoja_sedienta           Hoja Sedienta (crece al matar): a sigil breaks, its blood flies to the blade and the blade grows.
  al_borde_del_abismo     Al Borde del Abismo (60 a todos): from the edge of a chasm, with an almost empty heart, one crimson wave.
  romper_el_limite        Romper el Límite (Fuerza doble): chains hold a sword; they burst and there are two of light round it.
  despertar_del_coloso    Despertar del Coloso: every blow lights a crack in a stone giant until its eyes open and its fist falls.
  moneda_de_sangre        Moneda de Sangre: a coin turns, drops of blood fall on it and leap up as mana crystals.
  hoja_templada           Hoja Templada (cadena): a red-hot sword goes into the water and comes out blue among steam.
  la_inquebrantable       La Inquebrantable (vuelve cada turno): thrown at a sigil, it comes back turning to its stone.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, ellipse_ring
from warrior_art import shake, rising_chevrons
from rogue_pool_art import mana_drop, speed_lines
from rogue_pool_art_3 import slash_line
from warrior_pool_art import foe_sigil, blood_drop, splash, life_heart, sword, shield, contact_shadow, KW, LW
from warrior_pool_art_2 import forge_night, blood_altar
from warrior_pool_art_3 import warhammer, order_hall, canyon, quarry, red_chapel, misty_bridge
from warrior_pool_art_4 import ward_n, eclipse, smithy, mountain_shrine
from rogue_pool_art_6 import blood_moon
from mage_pool_art import KG, LG, lerp, smoke
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB

VIO = (K['violet4'], K['violet3'], K['violet1'])
CYA = (K['cyan4'], K['cyan3'], K['cyan1'])
STONE = (hexc('#1d1a2a'), hexc('#3a3650'), hexc('#5c5878'), hexc('#8a87a8'))


def ring(c, g, x, y, r, col, light, a=1.0, w=0.7, squash=1.0):
    m = ellipse_ring(c, x, y, max(0.6, r), max(0.6, r * squash), w)
    c.put(m, col, a); g.add(m, light, a)


def burst(c, g, f, born, x, y, cols, light, seed, arm=14, count=14, reach=22, gravity=0.08):
    """A star, a ring that opens and sparks: the hit every illustration uses."""
    age = f - born
    if 0 <= age <= 5:
        ring(c, g, x, y, 3 + reach * ease_out(age / 5.0), cols[1], light, 1 - age / 6.0, 1.1 - 0.12 * age)
    flash_star(c, g, f, born, x, y, arm, cols, light, 1.6)
    sparks(c, g, f, born, x, y, seed, count, (0.9, 2.5), 6, cols, light, gravity=gravity)


def beam(c, g, x0, y0, x1, y1, cols, light, a=1.0, w=1):
    m = c.line(x0, y0, x1, y1); wide = m
    for _ in range(w):
        wide = dilate(wide)
    c.put(wide, cols[1], 0.75 * a); c.put(m, cols[0], a); g.add(wide, light, a)


def last_hit(f, hits):
    ages = [f - h for h in hits if f >= h]
    return min(ages) if ages else -99


# ---------------------------------------------------------------------------------------- Aferrarse a la Vida
AV_HITS = (4, 9, 14)


def aferrarse_a_la_vida_frame(f):
    t = f / FRAMES
    c, g = blank()
    misty_bridge(c, g, t)
    x, y = 44.0, 33.0
    fill = (0.8, 0.45, 0.2, 0.07)[sum(1 for h in AV_HITS if f >= h)] if f < 21 else 0.07 + 0.73 * (f - 20) / 4.0
    age = last_hit(f, AV_HITS)
    jx = (2, -2, 1, 0)[age] if 0 <= age <= 3 else 0
    for i in range(3):                                                # the thread that will not let go
        r = 15.5 + i * 2.2
        th = np.arctan2(c.y - y, c.x - x)
        m = ellipse_ring(c, x + jx * 0.5, y, r, r * 0.92, 0.6) & (((th * 3 + t * 2 * math.pi * (1 if i % 2 else -1) + i) % (2 * math.pi)) < 3.6)
        hot = 1.0 if 0 <= age <= 3 else 0.45
        c.put(m, GOLD[0] if hot > 0.9 else GOLD[2], 0.95); g.add(m, LG['gold'], hot)
    for dx in (-1, 1):                                                # held from above by two cords
        cord = c.line(x + dx * 11 + jx, y - 12, 44 + dx * 20, 0); c.put(dilate(cord) & ~cord, K['ink'], 0.7); c.put(cord, GOLD[1]); g.add(cord, LG['gold'], 0.25)
    life_heart(c, g, x + jx, y, s=1.35, fill=fill, crack=0.3 * sum(1 for h in AV_HITS if h <= f < 21), flash=1.0 if age == 0 else 0.0, beat=max(0.0, math.sin(t * 8 * math.pi)) * 0.6)
    for i, h in enumerate(AV_HITS):
        a = f - h
        if -2 <= a <= 2:
            ang = (0.5, 2.6, -0.4)[i]
            slash_line(c, g, x, y, ang, 26, 3.2, (KW['crim1'], KW['crim3'], KW['crim5'], K['white']), LW['crimson'], 1.0 if a in (0, 1) else 0.45)
        sparks(c, g, f, h, x, y, 6001 + i, 14, (1.0, 2.6), 6, CRIM, LW['crimson'], gravity=0.14)
    if 15 <= f <= 20:                                                 # one point of life: a white spark in the dark glass
        s = c.disc(x, y + 6, 1.4 + 0.6 * math.sin(f * 2.1)); c.put(s, K['white']); g.add(dilate(dilate(s)), LG['gold'], 1.2)
        flash_star(c, g, f, 15, x, y + 6, 13, GOLD, LG['gold'], 1.6)
    finish(c, g, t, 6005, GOLD[0], KW['crim4'], LG['gold'])
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Contrapeso
def pan(c, g, x, y, topx, topy, w=11):
    for dx in (-1, 1):
        cord = c.line(topx, topy, x + dx * w, y); c.put(cord, GOLD[2])
    dish = (np.abs(c.x - x) <= w + 0.5) & (c.y >= y) & (c.y <= y + 4 * np.sqrt(np.clip(1 - ((c.x - x) / (w + 0.5)) ** 2, 0, 1)))
    c.put(outline_mask(dish), K['ink']); c.put(dish, GOLD[2]); c.put(dish & (c.y < y + 1), GOLD[0]); g.add(dish & (c.y < y + 1), LG['gold'], 0.3)


def contrapeso_frame(f):
    t = f / FRAMES
    c, g = blank()
    order_hall(c, g, t)
    k = ease_in_out(min(1.0, max(0.0, (f - 5) / 5.0))) if f < 18 else 1 - ease_in_out((f - 18) / 6.0)
    tilt = lerp(0.10, -0.26, k)                                       # the ward weighs more and more
    x, y = 44.0, 15.0
    post = c.rect(43, 13, 45, 57); base = c.rect(34, 57, 54, 59)
    c.put(outline_mask(post | base), K['ink']); c.put(post | base, GOLD[2]); c.put(c.rect(43, 13, 43, 57) | c.rect(34, 57, 54, 57), GOLD[0])
    co, si = math.cos(tilt), math.sin(tilt)
    lx, ly, rx, ry = x - 25 * co, y + 25 * si * -1, x + 25 * co, y + 25 * si
    bar = c.line(lx, ly, rx, ry); c.put(dilate(dilate(bar)), K['ink']); c.put(dilate(bar), GOLD[2]); c.put(bar, GOLD[0]); g.add(bar, LG['gold'], 0.3)
    knob = c.disc(x, y, 3.2); c.put(outline_mask(knob), K['ink']); c.put(knob, GOLD[1]); c.put(c.disc(x - 0.8, y - 0.8, 1.2), K['white'])
    pan(c, g, lx, ly + 26, lx, ly); pan(c, g, rx, ry + 22, rx, ry)
    shield(c, g, lx, ly + 15, W=8.5, H=21.0, flash=max(0.0, 1 - abs(f - 8) / 2.0))
    ward_n(c, g, lx, ly + 15, 9 + 4 * k, a=0.35 + 0.6 * k)
    sword(c, g, rx, ry + 17, -math.pi / 2, t, s=0.62, fury=0.4 * k, rune_gain=1 + k)
    if 0.9 < k:
        halo = ellipse_ring(c, rx, ry + 8, 11, 14, 0.7); c.put(halo, KW['crim4'], 0.7); g.add(halo, LW['crimson'], 0.7)
    for b in (9, 12, 15):
        rising_chevrons(c, g, f, rx, ry + 12, b, 7, KW['crim5'], LW['crimson'], count=2)
    flash_star(c, g, f, 10, rx, ry - 2, 13, CRIM, LW['crimson'], 1.5)
    finish(c, g, t, 6011, BLUE[1], KW['crim4'], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Dolor Compartido
DC_CUT, DC_ALL = 6, 11
DC_FOES = ((16.0, 17.0), (72.0, 17.0), (75.0, 45.0), (13.0, 45.0))


def dolor_compartido_frame(f):
    t = f / FRAMES
    c, g = blank()
    blood_altar(c, g, t)
    x, y = 44.0, 31.0
    cut, out = f - DC_CUT, f - DC_ALL
    for i, (sx, sy) in enumerate(DC_FOES):
        for j in range(26):                                           # threads of vein, with the pain running along them
            u = j / 25.0
            px, py = lerp(x, sx, u), lerp(y, sy, u) + math.sin(u * math.pi) * (5 if i % 2 else -5)
            m = c.pixel(px, py); c.put(dilate(m), K['ink'], 0.55); c.put(m, KW['crim2'])
            run = max(0.0, 1 - abs(u - (f - DC_CUT) / 5.0) * 5) if DC_CUT <= f <= DC_ALL + 1 else 0.0
            if run > 0:
                d = c.disc(px, py, 1.0 + run); c.put(d, KW['crim5'] if run < 0.75 else K['white'], run); g.add(d, LW['crimson'], 1.2 * run)
        jx = (2, -2, 1, 0)[out] if 0 <= out <= 3 else 0
        foe_sigil(c, g, sx + jx, sy, t, r=7.5, hit=out if 0 <= out <= 9 else -99)
        burst(c, g, f, DC_ALL, sx, sy, CRIM, LW['crimson'], 6021 + i, arm=13, count=9, reach=11)
        if 0 <= out <= 6:                                             # twice as long a cut
            slash_line(c, g, sx, sy, 0.7 + i, 13, 2.4, (KW['crim1'], KW['crim3'], KW['crim5'], K['white']), LW['crimson'], 1 - out / 7.0)
    life_heart(c, g, x + ((1, -1, 1, 0)[cut] if 0 <= cut <= 3 else 0), y, s=1.25, fill=0.8 if cut < 0 else 0.55 if f < 20 else 0.55 + 0.25 * (f - 19) / 4.0, crack=0.5 if 0 <= cut < 14 else 0.0, flash=1.0 if cut == 0 else 0.0, beat=max(0.0, math.sin(t * 4 * math.pi)) * 0.5)
    if -1 <= cut <= 3:
        slash_line(c, g, x, y, -0.7, 20, 3.0, (KW['crim1'], KW['crim3'], KW['crim5'], K['white']), LW['crimson'], 1.0 if cut >= 0 else 0.4)
    sparks(c, g, f, DC_CUT, x, y, 6027, 14, (0.8, 2.2), 6, CRIM, LW['crimson'], gravity=0.12)
    finish(c, g, t, 6029, KW['crim4'], KW['crim5'], LW['crimson'])
    if out == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Hierro en Bruto
HB_HITS = (5, 12, 19)


def hierro_en_bruto_frame(f):
    t = f / FRAMES
    c, g = blank()
    forge_night(c, g, t)
    age = last_hit(f, HB_HITS)
    n = sum(1 for h in HB_HITS if f >= h)
    x, y = 40.0, 47.0
    anvil = c.poly([(18, 48), (64, 48), (60, 53), (48, 54), (50, 61), (30, 61), (32, 54), (24, 53)])
    c.put(outline_mask(anvil), K['ink']); c.put(anvil, STONE[1]); c.put(anvil & (c.y < 49.5), STONE[3]); c.put(anvil & (c.y > 58), STONE[0])
    hot = 0.55 + (0.45 * (1 - age / 6.0) if 0 <= age <= 6 else 0.0)
    bar = c.poly([(19, 42), (59, 41), (62, 44), (59, 47), (20, 47), (17, 45)])       # a rough bar
    c.put(outline_mask(bar), K['ink']); c.put(bar, KG['fire1']); c.put(bar & (c.y < 45), KG['fire3']); c.put(bar & (c.y < 43) & (((c.x * 3 + c.y * 5) % 7) < 3), KG['fire5']); g.add(bar, LG['fire'], 0.55 * hot)
    c.put(bar & (((c.x * 5 + c.y * 11) % 19) < 1), STONE[1])
    ghost_a = 0.0 if age < 0 else (1.0, 0.9, 0.75, 0.55, 0.4, 0.25, 0.1)[age] if age <= 6 else 0.0
    if ghost_a > 0:                                                   # the sword that is inside
        sword(c, g, 25.0, 30.0 - age * 0.4, 0.0, t, s=0.95, ghost=(GOLD[1], 0.8 * ghost_a, LG['gold']))
    ph = min((h - f) % FRAMES for h in HB_HITS)                       # frames until the next blow
    lift = 1.0 if ph > 3 else (0.0, 0.45, 0.85, 1.0)[ph]
    if 0 <= age <= 1:
        lift = 0.0
    ang = lerp(2.35, 3.35, lift)
    warhammer(c, g, 72.0, 34.0 - 10 * lift, ang, s=0.95, glow=1 - lift)
    for i, h in enumerate(HB_HITS):
        burst(c, g, f, h, x + 6, y - 5, WARM, LG['fire'], 6031 + i, arm=17, count=16, reach=17, gravity=0.2)
    finish(c, g, t, 6035, KG['fire3'], GOLD[0], LG['fire'])
    if age == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Hoja Sedienta
HS_KILL = 8


def hoja_sedienta_frame(f):
    t = f / FRAMES
    c, g = blank()
    blood_moon(c, g, t)
    sx, sy = 65.0, 39.0
    age = f - HS_KILL
    grow = 0.0 if age < 3 else ease_out(min(1.0, (age - 2) / 6.0)) if f < 20 else 1 - (f - 19) / 5.0
    a = 1.0 if age < 1 else 0.0 if f < 20 else (f - 19) / 4.0
    if a > 0:
        foe_sigil(c, g, sx, sy, t, r=8.5, hit=age if age == 0 else -99, a=a)
    aim = -0.42
    d = -3.0 * min(1.0, max(0.0, (f - 4) / 3.0)) if f < HS_KILL else 9.0 * max(0.0, 1 - age / 6.0)
    gx, gy = 19 + math.cos(aim) * d, 53 + math.sin(aim) * d
    sword(c, g, gx, gy, aim, t, s=0.86 + 0.26 * grow, fury=0.25 + 0.75 * grow, rune_gain=1 + 1.2 * grow, glint=34 if f in (15, 16) else None)
    tipx, tipy = gx + math.cos(aim) * 20, gy + math.sin(aim) * 20
    if -1 <= age <= 2:
        slash_line(c, g, sx, sy, aim + 0.2, 19, 3.4, (KW['crim1'], KW['crim3'], KW['crim5'], K['white']), LW['crimson'], 1.0 if age in (0, 1) else 0.5)
    burst(c, g, f, HS_KILL, sx, sy, CRIM, LW['crimson'], 6041, arm=17, count=18, reach=16)
    for i in range(9):                                                # it drinks
        u = (age - 1 - i * 0.55) / 5.0
        if 0 <= u <= 1:
            th = i * 0.7
            px = lerp(sx + math.cos(th) * 9, tipx, u ** 1.4); py = lerp(sy + math.sin(th) * 9, tipy, u ** 1.4) - math.sin(u * math.pi) * (6 + i % 3 * 3)
            m = c.disc(px, py, 1.9 - 0.9 * u); c.put(outline_mask(m), K['ink'], 0.7); c.put(m, KW['crim4']); c.put(c.pixel(px - 0.5, py - 0.5), KW['crim5']); g.add(m, LW['crimson'], 0.9)
    flash_star(c, g, f, HS_KILL + 7, tipx + 4, tipy - 3, 14, CRIM, LW['crimson'], 1.6)
    rising_chevrons(c, g, f, gx + 4, gy - 8, HS_KILL + 7, 7, KW['crim5'], LW['crimson'], count=3)
    finish(c, g, t, 6045, KW['crim4'], KW['crim5'], LW['crimson'])
    if age == 0:
        shake(c, g, -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Al Borde del Abismo
AB_CUT = 10


def al_borde_del_abismo_frame(f):
    t = f / FRAMES
    c, g = blank()
    canyon(c, g, t)
    cliff = c.poly([(0, 44), (27, 44), (31, 47), (28, 52), (30, 58), (26, 64), (0, 64)])
    c.put(outline_mask(cliff), K['ink']); c.put(cliff, STONE[1]); c.put(cliff & (c.y < 45.5), STONE[3]); c.put(cliff & (((c.x * 3 + c.y * 7) % 17) < 1), STONE[0]); c.put(cliff & (c.x > 25), STONE[2])
    if f % 8 in (3, 4, 5):                                            # pebbles over the edge
        c.put(c.pixel(33, 49 + (f % 8 - 3) * 5), STONE[3])
    age = f - AB_CUT
    beat = 1.0 if f % 6 < 2 else 0.0
    life_heart(c, g, 13.0, 17.0, s=0.95, fill=0.12, crack=0.7, beat=beat, flash=0.5 if age == 0 else 0.0)
    ring(c, g, 13, 17, 11 + 2 * beat, KW['crim4'], LW['crimson'], 0.35 + 0.5 * beat, 0.6)
    foes = ((52.0, 18.0), (72.0, 28.0), (58.0, 44.0))
    for i, (sx, sy) in enumerate(foes):
        h = age - 2 - i
        foe_sigil(c, g, sx + ((2, -2, 1)[h] if 0 <= h <= 2 else 0), sy, t, r=7.5, hit=h if 0 <= h <= 9 else -99)
    if age < 0:
        w = min(1.0, max(0.0, (f - 4) / 5.0)); ang = lerp(-1.2, -2.5, ease_in_out(w))
    elif age <= 2:
        ang = (-1.4, 0.1, 0.45)[age]
    else:
        ang = lerp(0.45, -1.2, ease_in_out(min(1.0, (age - 2) / 10.0)))
    sword(c, g, 20.0, 40.0, ang, t, s=0.82, fury=1.0, rune_gain=1.4)
    if 0 <= age <= 7:                                                 # one single wave
        r = 14 + age * 10.5; k = 1 - age / 8.0
        th = np.arctan2(c.y - 38, c.x - 18); d = np.hypot(c.x - 18, c.y - 38)
        w = 6.5 * np.clip(np.cos(np.clip(th * 1.05, -1.5, 1.5)), 0, 1)
        m = (np.abs(d - r) <= w * 0.5) & (np.abs(th) < 1.35) & (d > 8)
        c.put(m, KW['crim3'], k); core = m & (d > r - w * 0.05); c.put(core, KW['crim5'], k); c.put(m & (d > r + w * 0.32), K['white'], k); g.add(m, LW['crimson'], 1.2 * k)
    for i, (sx, sy) in enumerate(foes):
        burst(c, g, f, AB_CUT + 2 + i, sx, sy, CRIM, LW['crimson'], 6051 + i, arm=16, count=12, reach=13)
    finish(c, g, t, 6055, KW['crim4'], KW['crim5'], LW['crimson'])
    if age in (0, 2):
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Romper el Límite
RL_BREAK = 10


def romper_el_limite_frame(f):
    t = f / FRAMES
    c, g = blank()
    eclipse(c, g, t)
    x, y = 44.0, 52.0
    age = f - RL_BREAK
    strain = min(1.0, max(0.0, (f - 3) / 6.0)) if age < 0 else 0.0
    jx = round(math.sin(f * 5.0) * 1.4 * strain)
    free = 0.0 if age < 0 else 1.0 if f < 20 else 1 - (f - 19) / 5.0
    if free > 0:                                                      # twice as strong: two more of light
        sp = 13 * ease_out(min(1.0, (age + 1) / 4.0)) * free
        for s in (-1, 1):
            sword(c, g, x + s * sp, y - 1, -math.pi / 2 + s * 0.20, t, s=0.95, ghost=(KW['crim5'], 0.75 * free, LW['crimson']))
    sword(c, g, x + jx, y, -math.pi / 2, t, s=1.12, fury=0.25 + 0.75 * max(strain, free), rune_gain=1 + strain + free)
    if age < 0 or f >= 20:                                            # two crossed chains
        k = 1.0 if age < 0 else (f - 19) / 5.0
        for s in (-1, 1):
            for i in range(9):
                u = i / 8.0
                px, py = lerp(x - s * 38, x + s * 38, u), lerp(12, 52, u) - math.sin(u * math.pi) * -2
                m = ellipse_ring(c, px + jx * (1 - abs(u - 0.5) * 2), py, 3.6, 2.6, 0.75); c.put(outline_mask(m), K['ink'], k); c.put(m, STONE[3] if i % 2 else STONE[2], k); c.put(m & (c.y < py - 1), K['white'], k)
                if strain > 0.4:
                    c.put(m, KW['crim4'], (strain - 0.4) * 0.9); g.add(m, LW['crimson'], 0.6 * strain)
    elif age <= 7:                                                    # they burst
        for i in range(16):
            th = i * 2 * math.pi / 16 + 0.2; r = 6 + age * (4.5 + i % 3 * 1.3)
            px, py = x + math.cos(th) * r, 32 + math.sin(th) * r * 0.8 + age * age * 0.25
            m = ellipse_ring(c, px, py, 3.0, 2.0, 0.8) & (c.x > px - 1 if i % 2 else c.y < py + 1); c.put(outline_mask(m), K['ink'], 1 - age / 9.0); c.put(m, STONE[3], 1 - age / 9.0); g.add(m, LW['crimson'], 0.5 * (1 - age / 8.0))
    burst(c, g, f, RL_BREAK, x, 32, CRIM, LW['crimson'], 6061, arm=24, count=26, reach=34)
    for b in (RL_BREAK + 2, RL_BREAK + 4, RL_BREAK + 6):
        for s in (-1, 1):
            rising_chevrons(c, g, f, x + s * 26, 50, b, 7, KW['crim5'], LW['crimson'], count=2)
    finish(c, g, t, 6065, KW['crim4'], KW['crim5'], LW['crimson'])
    if age == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Despertar del Coloso
CO_HITS, CO_WAKE, CO_FALL = (2, 5, 8), 11, 16


def despertar_del_coloso_frame(f):
    t = f / FRAMES
    c, g = blank()
    quarry(c, g, t)
    n = sum(1 for h in CO_HITS if f >= h) if f < 21 else 0
    awake = 0.0 if f < CO_WAKE else min(1.0, (f - CO_WAKE + 1) / 2.0) if f < 21 else max(0.0, 1 - (f - 20) / 3.0)
    up = 4 * awake
    head = c.poly([(26, 30 - up), (31, 13 - up), (43, 8 - up), (55, 13 - up), (59, 30 - up), (54, 40 - up), (31, 40 - up)])
    body = c.poly([(4, 64), (8, 44 - up), (22, 34 - up), (64, 34 - up), (78, 44 - up), (84, 64)])
    whole = head | body
    c.put(outline_mask(whole), K['ink']); c.put(body, STONE[1]); c.put(head, STONE[2])
    c.put(whole & ~shift(whole, 1, 1), STONE[3]); c.put(head & (c.x > 50), STONE[1]); c.put(whole & (((c.x * 7 + c.y * 3) % 23) < 1), STONE[0])
    jaw = c.poly([(34, 32 - up), (51, 32 - up), (49, 36 - up), (36, 36 - up)]); c.put(jaw, STONE[0]); c.put(jaw & ((c.x % 4) < 1), STONE[2])
    brow = c.poly([(30, 20 - up), (42, 23 - up), (54, 20 - up), (54, 17 - up), (42, 19 - up), (30, 17 - up)]); c.put(brow, STONE[0])
    cracks = (((20, 40), (27, 48), (24, 55), (31, 62)), ((60, 38), (57, 46), (64, 52), (60, 60)), ((43, 9), (41, 15), (46, 20), (43, 27)))
    for i, pts in enumerate(cracks):                                  # each wound lights one
        lit = i < n
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            m = c.line(ax, ay - up, bx, by - up) & whole; c.put(m, KG['fire3'] if lit else STONE[0]); g.add(m, LG['fire'], 1.0 if lit else 0.0)
            if lit:
                c.put(shift(m, 1, 0) & whole, KG['fire1'])
        burst(c, g, f, CO_HITS[i], pts[1][0], pts[1][1] - up, WARM, LG['fire'], 6071 + i, arm=11, count=8, reach=9)
    for ex in (36.0, 49.0):
        e = ((c.x - ex) / 3.6) ** 2 + ((c.y - 25 + up) / 1.9) ** 2 <= 1; c.put(e, K['ink'])
        if awake > 0:
            e2 = ((c.x - ex) / 3.6) ** 2 + ((c.y - 25 + up) / (1.9 * awake)) ** 2 <= 1; c.put(e2, KG['fire3']); c.put(e2 & (np.abs(c.x - ex) < 1.4), K['white']); g.add(dilate(e2), LG['fire'], 1.3 * awake)
        flash_star(c, g, f, CO_WAKE, ex, 25 - up, 14, WARM, LG['fire'], 1.6)
    age = f - CO_FALL
    if f >= CO_WAKE and f < 22:                                       # and the fist falls
        fy = 6.0 - 8 * min(1.0, (f - CO_WAKE) / 3.0) if age < 0 else (30, 46, 46, 44, 38, 26)[min(5, age)]
        fist = c.poly([(64, fy - 9), (81, fy - 9), (84, fy - 4), (84, fy + 6), (79, fy + 9), (65, fy + 9), (61, fy + 4), (61, fy - 4)])
        arm = c.poly([(67, fy - 40), (79, fy - 40), (80, fy - 8), (66, fy - 8)])
        c.put(outline_mask(fist | arm), K['ink']); c.put(arm, STONE[1]); c.put(fist, STONE[2]); c.put(fist & (c.y < fy - 6), STONE[3]); c.put(fist & (((c.x - 61) % 6) < 1) & (c.y > fy), STONE[0]); g.add(outline_mask(fist), LG['fire'], 0.5)
    burst(c, g, f, CO_FALL + 1, 72, 54, WARM, LG['fire'], 6077, arm=22, count=22, reach=30, gravity=0.18)
    smoke(c, f, CO_FALL + 1, 72, 58, count=7, life=7, seed=6079, spread=14)
    finish(c, g, t, 6078, KG['fire3'], GOLD[0], LG['fire'])
    if age in (1, 2):
        shake(c, g, 0, 1 if age == 1 else -1)
    return c, g


# ---------------------------------------------------------------------------------------- Moneda de Sangre
def moneda_de_sangre_frame(f):
    t = f / FRAMES
    c, g = blank()
    red_chapel(c, g, t)
    x, y = 44.0, 40.0
    a = f % 8
    pulse = max(0.0, 1 - a / 4.0)
    ring(c, g, x, y, 17 + a * 1.2, KW['crim4'], LW['crimson'], 0.8 * (1 - a / 8.0), 0.8, 0.55)
    w = max(1.6, 12.5 * abs(math.cos(t * 2 * math.pi)))
    q = np.hypot((c.x - x) / w, (c.y - y) / 12.5)
    face = q <= 1
    c.put(outline_mask(face), K['ink']); c.put(face, GOLD[2]); c.put(face & (c.x < x + w * 0.1) & (c.y < y + 4), GOLD[1])
    c.put(face & (q > 0.80), GOLD[1]); c.put(face & (q > 0.80) & (c.y < y - 3), GOLD[0]); c.put(face & (np.abs(q - 0.74) < 0.07), hexc('#6a3f16')); g.add(face & (q > 0.8), LG['gold'], 0.25 + 0.4 * pulse)
    low = face & (q < 0.72) & (c.y > y + 2 + np.sin(c.x * 0.6 + t * 4 * math.pi) * 1.0)      # filling with her blood
    c.put(low, KW['crim3']); c.put(low & ~shift(low, 0, 1), KW['crim5']); g.add(low, LW['crimson'], 0.4)
    dx, dy = (c.x - x) / (w / 12.5), c.y - y + 1                       # a drop struck on it
    drop = (np.hypot(dx, dy - 1.5) <= 3.4) | ((dy < 1.5) & (dy > -6) & (np.abs(dx) <= (dy + 6) * 0.45))
    c.put(face & drop, KW['crim4']); c.put(face & drop & (dx < -0.6) & (dy < 1), KW['crim5']); g.add(face & drop, LW['crimson'], 0.5 + 0.5 * pulse)
    fall = min(1.0, a / 3.0)                                          # a drop falls in…
    if a <= 3:
        blood_drop(c, g, x, lerp(4, y - 9, fall ** 1.6), s=1.25, stretch=1.0 + 0.5 * fall)
    splash(c, g, f, (f // 8) * 8 + 3, x, y - 10, seed=6081 + f // 8, count=9)
    k = f // 8
    for i in range(3):                                                # …and a crystal leaps out
        born = i * 8 + 3; age = (f - born) % FRAMES
        if age <= 13:
            u = min(1.0, age / 6.0); tx = (15.0, 73.0, 44.0)[i]; ty = (20.0, 20.0, 11.0)[i]
            px = lerp(x, tx, ease_out(u)); py = lerp(y - 8, ty, ease_out(u)) - math.sin(u * math.pi) * 5
            mana_drop(c, g, px, py, size=1.5 * (1.0 if age < 11 else (14 - age) / 3.0), gain=1.4)
            if age == 6:
                flash_star(c, g, 0, 0, tx, ty, 9, BLUE, LB, 1.4)
            flash_star(c, g, age, 6, tx, ty, 9, BLUE, LB, 1.2)
    finish(c, g, t, 6085, KW['crim4'], BLUE[1], LW['crimson'])
    return c, g


# ---------------------------------------------------------------------------------------- Hoja Templada
HT_IN, HT_OUT = 7, 14


def hoja_templada_frame(f):
    t = f / FRAMES
    c, g = blank()
    smithy(c, g, t)
    x = 44.0
    if f < HT_IN:
        dip = 0.0 if f < 4 else ((f - 3) / 4.0) ** 2
    elif f < HT_OUT:
        dip = 1.0
    elif f < 20:
        dip = 1 - ease_out((f - HT_OUT + 1) / 6.0)
    else:
        dip = 0.0
    hot = 1.0 if f < HT_IN else max(0.0, 1 - (f - HT_IN) / 4.0) if f < 20 else (f - 19) / 5.0
    gy = lerp(9.0, 28.0, dip)
    sword(c, g, x, gy, math.pi / 2, t, s=1.02, rune_gain=1.5 if hot < 0.3 else 0.4)
    blade = (np.abs(c.x - x) <= 2.6) & (c.y > gy + 3) & (c.y < min(gy + 37, 43))
    lit = blade & (c.px[..., 3] > 0) & (c.px[..., :3].sum(axis=2) > 0.9)
    if hot > 0.02:
        c.put(lit, KG['fire3'], hot); c.put(lit & (np.abs(c.x - x) < 1), KG['fire5'], hot); g.add(blade, LG['fire'], 0.9 * hot)
    elif 14 <= f < 20:
        halo = dilate(dilate(blade)) & ~blade; c.put(halo, CYA[1], 0.5); g.add(halo, L['cyan'], 0.9)
    barrel = c.poly([(24, 44), (64, 44), (61, 63), (27, 63)]); water = (np.abs(c.x - x) <= 19) & (np.abs(c.y - 44) <= 2.6) & (((c.x - x) / 19.5) ** 2 + ((c.y - 44) / 2.8) ** 2 <= 1)
    c.put(outline_mask(barrel | water), K['ink']); c.put(barrel, hexc('#4a2c20')); c.put(barrel & (((c.x - 24) % 8) < 1), hexc('#2a1812')); c.put(barrel & (np.abs(c.y - 49) < 1), STONE[2]); c.put(barrel & (np.abs(c.y - 58) < 1), STONE[2])
    back = water & (c.y < 44 - 0.5); c.put(water, BLUE[2]); c.put(back & (((c.x + f) % 5) < 2), BLUE[1]); g.add(water, LB, 0.4 + (0.6 if HT_IN <= f < HT_IN + 5 else 0.0))
    if dip > 0.25:                                                    # the blade enters behind the rim
        c.put((np.abs(c.x - x) <= 2.4) & (c.y >= 41) & (c.y <= 44), KG['fire3'] if hot > 0.2 else CYA[1])
    for i in range(4):                                                # steam
        smoke(c, f, HT_IN + i, x + (i - 1.5) * 9, 42, count=5, life=9, seed=6091 + i, spread=5, rise=2.4, big=1.4, cols=(hexc('#8fa6c8'), hexc('#dfe8f8')))
    sparks(c, g, f, HT_IN, x, 43, 6095, 20, (1.0, 2.8), 7, CYA, L['cyan'], gravity=0.18)
    flash_star(c, g, f, HT_IN, x, 43, 20, CYA, L['cyan'], 1.8)
    flash_star(c, g, f, 18, x + 1, 30, 18, CYA, L['cyan'], 1.8)
    finish(c, g, t, 6097, KG['fire3'], CYA[1], L['cyan'])
    if f == HT_IN:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- La Inquebrantable
IN_GO, IN_HIT, IN_BACK = 4, 9, 16


def la_inquebrantable_frame(f):
    t = f / FRAMES
    c, g = blank()
    mountain_shrine(c, g, t)
    hx, hy, sx, sy = 20.0, 34.0, 69.0, 21.0
    rock_ = c.poly([(5, 64), (8, 54), (15, 50), (26, 50), (33, 55), (37, 64)])
    c.put(outline_mask(rock_), K['ink']); c.put(rock_, STONE[1]); c.put(rock_ & ~shift(rock_, 1, 1), STONE[3]); c.put(rock_ & (((c.x * 5 + c.y * 7) % 19) < 1), STONE[0])
    age = f - IN_HIT
    foe_sigil(c, g, sx + ((2, -1, 1)[age] if 0 <= age <= 2 else 0), sy, t, r=8.5, hit=age if 0 <= age <= 9 else -99)
    if f < IN_GO or f >= IN_BACK:                                     # at home, in the stone
        rays = ((np.arctan2(c.y - 50, c.x - hx) * 7 / math.pi + t * 2) % 2 < 0.5) & (np.hypot(c.x - hx, c.y - 50) < 30) & (c.y < 50)
        c.put(rays, GOLD[1], 0.16); g.add(rays, LG['gold'], 0.22)
        sword(c, g, hx, hy - 10, math.pi / 2, t, s=0.92, cut=None, rune_gain=1.6, glint=12 if f in (18, 19) else None)
        c.put(rock_ & (c.y > 50), STONE[1]); c.put(rock_ & (c.y > 50) & (((c.x * 5 + c.y * 7) % 19) < 1), STONE[0]); c.put(rock_ & (np.abs(c.y - 51) < 0.7) & (np.abs(c.x - hx) > 2), STONE[3])
    else:                                                             # there and back, turning
        if f <= IN_HIT:
            u = (f - IN_GO + 1) / (IN_HIT - IN_GO + 1.0); px, py = lerp(hx, sx, u), lerp(hy, sy, u) - math.sin(u * math.pi) * 6
        else:
            u = (f - IN_HIT) / float(IN_BACK - IN_HIT); px, py = lerp(sx, hx, u), lerp(sy, hy - 4, u) + math.sin(u * math.pi) * 18
        th = -f * 1.15
        for j in range(3):
            aa = th + (j + 1) * 0.5
            sword(c, g, px - math.cos(aa) * 9, py - math.sin(aa) * 9, aa, t, s=0.66, ghost=(CYA[1], 0.45 - 0.13 * j, L['cyan']))
        sword(c, g, px - math.cos(th) * 9, py - math.sin(th) * 9, th, t, s=0.66, rune_gain=1.8)
        ring(c, g, px, py, 15, CYA[1], L['cyan'], 0.7, 0.7)
    burst(c, g, f, IN_HIT, sx, sy, GOLD, LG['gold'], 6101, arm=19, count=18, reach=17)
    burst(c, g, f, IN_BACK, hx, 48, CYA, L['cyan'], 6103, arm=17, count=14, reach=20)
    finish(c, g, t, 6105, GOLD[0], CYA[1], LG['gold'])
    if f in (IN_HIT, IN_BACK):
        shake(c, g, 0, 1)
    return c, g


ILLUSTRATIONS = {
    'aferrarse_a_la_vida': aferrarse_a_la_vida_frame, 'contrapeso': contrapeso_frame, 'dolor_compartido': dolor_compartido_frame, 'hierro_en_bruto': hierro_en_bruto_frame,
    'hoja_sedienta': hoja_sedienta_frame, 'al_borde_del_abismo': al_borde_del_abismo_frame, 'romper_el_limite': romper_el_limite_frame, 'despertar_del_coloso': despertar_del_coloso_frame,
    'moneda_de_sangre': moneda_de_sangre_frame, 'hoja_templada': hoja_templada_frame, 'la_inquebrantable': la_inquebrantable_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
