"""Animated pixel-art illustrations for the second lot of cards made to break the game (Domain BreakerContent; 88x64, 24 frames at 12 fps, seamless loop), sixth part:
the dates, the ice, the ink, the poison, the daggers and the rules.
  bucle_temporal        Bucle Temporal (cada Cita se vuelve a poner): the hand reaches the gem and the gem runs on, along a ribbon that bites its own tail.
  tres_dos_uno          Tres, Dos, Uno (en 2 turnos, Multi ×3): 3, 2, 1 on a tumbling board, and the × fills the picture.
  bola_de_nieve         Bola de Nieve (cada vez que uno se congela, el doble): a snowball rolls down over frozen sigils, bigger after each.
  corazon_de_glaciar    Corazón de Glaciar (el daño a un Congelado se acumula): blows go into the ice and stay lit in it; it breaks and gives them all back.
  cero_absoluto         Cero Absoluto (duplica los elementos; congela a quien tenga 10): the thermometer falls to the bottom, the glyphs double and everything is ice.
  tinta_de_oro          Tinta de Oro (la Página se vuelve dorada): a pen dipped in gold writes a line and the gold runs over the whole page.
  coctel                Cóctel (Veneno por cada estado malo): four drops of four colours fall into one glass, and the poison climbs over the rim.
  pulso_venenoso        Pulso Venenoso (cada 4 cartas, el Veneno actúa): a green heartbeat crosses three sigils; at the fourth beat they all burn.
  daga_madre            Daga Madre (cada 5 Dagas, una Maestra): five small daggers fly into the shape of one, and it stays.
  daga_maestra          Daga Maestra (el daño de esas 5, a todos): the great dagger crosses the picture and three sigils with it.
  igualar               Igualar (las tres valen lo que la más alta): three columns of different height; the two short ones climb to the third.
  reglas_nuevas         Reglas Nuevas (una regla al azar cada turno): a stone tablet turns over and over, with another sign on each face.
  tabla_de_multiplicar  Tabla de Multiplicar (duplica sus estados malos): on a school slate each sign gets its × 2 and becomes two.
  espejo_de_males       Espejo de Males (tus males pasan a él, duplicados): what hangs round the heart enters a mirror and comes out, twice, round the sigil.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask, paint_dagger, dagger_labels
from mage_art import sparks, flame
from warrior_art import shake
from rogue_pool_art import dagger
from rogue_pool_art_3 import slash_line, night_forest
from rogue_pool_art_4 import attic, mirror_hall, nebula
from rogue_pool_art_5 import blade_hall
from rogue_pool_art_6 import swamp_night, clock_tower
from warrior_pool_art import foe_sigil, life_heart, blood_drop, KW, LW
from warrior_pool_art_2 import dungeon_wall, helm
from warrior_pool_art_3 import standing_stones
from warrior_pool_art_4 import snowfall, snowy_pass, frozen_lake
from mage_pool_art import KG, LG, lerp, smoke, elem_glyph, arcane_hall, wizard_tower, bolt_lightning
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB, CRIM_PAL, GOLD_PAL
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from strategy_art import sheet, writing, quill, inkwell, clock
from strategy_art_2 import ICE, LICE, ice_block, shatter_panes, slate, digits
from strategy_art_5 import card
from breaker_art import HOT, box, times, number, multi, pop_of, grow, night
from breaker_art_2 import gold_star, star5

TOXIN = (hexc('#e2ffa8'), hexc('#8fe04a'), hexc('#3a8a2a'), hexc('#123c1a')); LT = np.array([0.45, 1.0, 0.3, 1])


def ill(c, g, x, y, kind, s=1.0, a=1.0, lit=0.5):
    """A bad status as a sign: 0 poison (a drop), 1 burn (a flame), 2 weak (a broken sword), 3 vulnerable (a cracked shield)."""
    lx, ly = (c.x - x) / s, (c.y - y) / s; pal = ((TOXIN[0], TOXIN[1], TOXIN[2]), (hexc('#fff0b0'), hexc('#ff8a2a'), hexc('#b8341a')), (hexc('#f0e0ff'), hexc('#c79bff'), hexc('#6a3aa8')), (hexc('#ffd0c0'), hexc('#ff6a5a'), hexc('#9a1a2a')))[kind]; li = (LT, LG['ember'], L['violet'], LW['crimson'])[kind]; cut = np.zeros((AH, AW), bool)
    if kind == 0:
        m = (np.hypot(lx, ly - 1.4) <= 3.5) | ((ly < 1) & (ly > -5.6) & (np.abs(lx) <= (ly + 5.6) * 0.55))
    elif kind == 1:
        m = ((np.hypot(lx, ly - 1.6) <= 3.5) | ((ly < 2) & (ly > -5.8) & (np.abs(lx + 0.9 * np.sin(ly * 0.8)) <= (ly + 5.8) * 0.48))) & ~((np.hypot(lx, ly - 3.2) <= 1.3))
    elif kind == 2:
        m = ((np.abs(lx + ly) <= 1.5) & (np.abs(lx - ly) <= 9.5)) | ((np.abs(lx - ly + 5.2) <= 1.4) & (np.abs(lx + ly) <= 5)); cut = np.abs(lx - ly - 2.4 - 0.8 * np.sin((lx + ly) * 2)) <= 1.0; m &= ~cut
    else:
        m = (np.abs(lx) <= 4.4) & (ly >= -4.8) & (ly <= 5.6 - np.abs(lx) * 1.25); cut = np.abs(lx - 0.9 * np.sin(ly * 1.5)) <= 0.75; m &= ~cut
    c.put(outline_mask(m), K['ink'], a); c.put(m, pal[1], a); c.put(m & ~shift(m, -1, -1), pal[2], a); c.put(m & ~shift(m, 1, 1), pal[0], a); g.add(m, li, lit * a); return m


# ---------------------------------------------------------------------------------------- Bucle Temporal
def bucle_temporal_frame(f):
    t = f / FRAMES; c, g = blank(); nebula(c, g, t); x, y = 44.0, 30.0; an = t * 2 * math.pi - math.pi / 2; hit = 12; r = np.hypot(c.x - x, c.y - y); th = np.arctan2(c.y - y, c.x - x)
    lp = (r >= 21.5) & (r <= 26.5); q = ((th - an) / (2 * math.pi)) % 1; c.put(outline_mask(lp), K['ink']); c.put(lp, VIO[2]); c.put(lp & (((q * 24) % 2) < 1), VIO[1]); c.put(lp & (r > 25.4), VIO[0]); g.add(lp, L['violet'], 0.22 + 0.7 * np.clip(q - 0.6, 0, 1))
    hx, hy = x + math.cos(an) * 24, y + math.sin(an) * 24; ta = an + math.pi / 2; hd = c.poly([(hx + math.cos(ta) * 9, hy + math.sin(ta) * 9), (hx + math.cos(an) * 6.5, hy + math.sin(an) * 6.5), (hx - math.cos(an) * 6.5, hy - math.sin(an) * 6.5)]); c.put(outline_mask(hd), K['ink']); c.put(hd, VIO[0]); g.add(hd, L['violet'], 1.2)
    clock(c, g, x, y, 16.5, (t * 2) % 1, t % 1, glow=0.35); gm = (f - hit) % FRAMES; k = ease_in_out(min(1.0, gm / 6.0)); a0 = -math.pi / 2 + math.pi + k * 2 * math.pi
    for j in range(3):                                                 # the gem that the hand reaches runs on
        aj = a0 - j * 0.22 * (gm < 7); gx, gy = x + math.cos(aj) * 12.5, y + math.sin(aj) * 12.5; m = np.abs(c.x - gx) + np.abs(c.y - gy) <= 3.2 - j * 0.8; c.put(outline_mask(m), K['ink'], 1 - 0.3 * j); c.put(m, CYA[min(2, j)], 1 - 0.3 * j); g.add(m, L['cyan'], 1.2 - 0.4 * j)
    burst(c, g, f, hit, x, y + 12.5, CYA, L['cyan'], 9951, arm=15, count=16, reach=18); finish(c, g, t, 9952, VIO[0], CYA[1], L['violet']); return c, g


# ---------------------------------------------------------------------------------------- Tres, Dos, Uno
def tres_dos_uno_frame(f):
    t = f / FRAMES; c, g = blank(); clock_tower(c, g, t); marks = (0, 5, 10); boom = 15; x, y = 44.0, 31.0
    if f < boom:
        i = 2 if f >= 10 else 1 if f >= 5 else 0; a = f - marks[i]; fl = min(1.0, a / 2.0); fr = box(c, x - 19, y - 25, x + 19, y + 25); c.put(outline_mask(fr), K['ink']); c.put(fr, GOLD[2]); c.put(fr & ~shift(fr, 1, 1), GOLD[0]); pa = box(c, x - 16, y - 22, x + 16, y + 22); c.put(pa, hexc('#15121f')); c.put(pa & (c.y < y), hexc('#221d33')); d = digits(c, str(3 - i), x, y, 7); lf = 1.0 if a >= 2 else 0.35; pal = (CYA, VIO, (HOT[0], HOT[1], HOT[2]))[i]
        c.put(d, pal[1]); c.put(d & (c.y < y), pal[0]); g.add(d, (L['cyan'], L['violet'], LG['gold'])[i], 0.7 + 0.9 * max(0.0, 1 - a / 4.0))
        if a < 2:                                                      # the leaf that falls
            hh = 22 * (1 - fl) if a == 0 else 9; q = pa & (c.y < y) & (c.y > y - hh - 2); c.put(q, hexc('#3a3352')); c.put(q & (c.y > y - 2), K['ink'])
        c.put(box(c, x - 16, y, x + 16, y), K['ink']); c.put(box(c, x - 18, y - 2, x - 16, y + 2) | box(c, x + 16, y - 2, x + 18, y + 2), K['steel3'])
        for k in range(3):
            on = k <= i; m = c.disc(9, 50 - k * 12, 3.2); c.put(outline_mask(m), K['ink']); c.put(m, pal[1] if on else STONE[1]); g.add(m, LG['gold'], 0.8 if on else 0)
            m = c.disc(79, 50 - k * 12, 3.2); c.put(outline_mask(m), K['ink']); c.put(m, pal[1] if on else STONE[1]); g.add(m, LG['gold'], 0.8 if on else 0)
    else:
        a = f - boom; k = min(1.12, grow(a + 1, 3)) * (1.0 if f < 21 else (24 - f) / 3.0); times(c, g, x - 13, y, 2.5 * k, 1.2); number(c, g, '3', x + 19, y, max(1, int(round(6 * k))), 1.0) if k > 0.2 else None
        for q in range(10):
            an = q * math.pi / 5 + t * 2; l = c.line(x + math.cos(an) * (30 + a * 2), y + math.sin(an) * (22 + a * 2), x + math.cos(an) * (40 + a * 3), y + math.sin(an) * (32 + a * 3)); c.put(l, HOT[0], max(0.0, 1 - a / 8.0)); g.add(l, LG['gold'], max(0.0, 1 - a / 8.0))
    burst(c, g, f, boom, x, y, HOT, LG['gold'], 9961, arm=34, count=34, reach=40); shake(c, g, 1 if f == boom else -1 if f == boom + 1 else 0, 1 if f in (5, 10, boom) else 0); finish(c, g, t, 9962, GOLD[0], VIO[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Bola de Nieve
def bola_de_nieve_frame(f):
    t = f / FRAMES; c, g = blank(); snowy_pass(c, g, t); sl = lambda x: 27 + 0.42 * x; gr = c.y > sl(c.x); c.put(gr, hexc('#a8c4e8')); c.put(gr & (c.y < sl(c.x) + 2), K['white']); c.put(gr & (c.y > sl(c.x) + 8) & (((c.x + c.y) % 3) < 1), hexc('#7a9ccc')); foes = ((24, 6), (47, 11)); u = f / 20.0; x = lerp(-10, 100, min(1.0, u) ** 1.35); n = sum(f >= h for _, h in foes)
    for i, (fx, h) in enumerate(foes):
        fy = sl(fx) - 8; a = f - h
        if a < 0 or f >= 22:
            ice_block(c, g, fx, fy, 7.5, f, seed=3 + i); foe_sigil(c, g, fx, fy, 0, r=4.5, a=0.8)
        else:
            shatter_panes(c, g, f, h, fx, fy, 9971 + i, n=14, life=8); burst(c, g, f, h, fx, fy, (ICE[0], ICE[1], ICE[2]), LICE, 9973 + i, arm=13, count=12, reach=14)
    R = (5.5, 9.5, 16.0)[n]; last = max([h for _, h in foes if f >= h] or [-9]); R0 = (5.5, 5.5, 9.5)[n]; R = lerp(R0, R, min(1.0, grow(f - last + 1, 3))) if n else R; y = sl(x) - R * 0.86
    if x < 100:
        m = c.disc(x, y, R); c.put(outline_mask(m), hexc('#24406e')); c.put(m, hexc('#d8e8fc')); c.put(m & (np.hypot(c.x - x + R * 0.35, c.y - y + R * 0.35) < R * 0.75), K['white']); c.put(m & (np.hypot(c.x - x + R * 0.3, c.y - y + R * 0.3) > R * 1.08), hexc('#88acd8')); an = x / max(4.0, R)
        for k in range(5):
            q = c.disc(x + math.cos(an + k * 1.26) * R * 0.6, y + math.sin(an + k * 1.26) * R * 0.6, 0.9 + R * 0.05); c.put(q & m, hexc('#a8c4e8'))
        g.add(m, LICE, 0.18); sparks(c, g, f, f - f % 2, x - R * 0.5, sl(x), 9976 + f // 2, 5 + n * 3, (0.6, 1.8), 4, (K['white'], ICE[1], ICE[2]), LICE, gravity=0.05, spread=(math.pi * 1.1, math.pi * 1.6))
    snowfall(c, g, t, count=20, seed=9978); shake(c, g, 0, (f % 2) if n == 2 and f < 18 else 0); finish(c, g, t, 9979, K['white'], ICE[1], LICE); return c, g


# ---------------------------------------------------------------------------------------- Corazón de Glaciar
def corazon_de_glaciar_frame(f):
    t = f / FRAMES; c, g = blank(); frozen_lake(c, g, t); x, y = 44.0, 32.0; hits = (2, 5, 8, 11); boom = 16; n = sum(f >= h for h in hits)
    if f < boom:
        ice_block(c, g, x, y, 24, f, cracks=min(3, max(0, n - 1)), flash=0.5 if f in hits else 0.0, seed=5); foe_sigil(c, g, x, y, t, r=9.0, a=0.85)
        for i in range(n):                                             # each blow stays inside, lit
            an = (-0.75, 0.75, 0.2, -1.35)[i]; s = 1 + 0.25 * math.sin(t * 8 * math.pi + i); slash_line(c, g, x + (-10, 10, -2, 5)[i], y + (-6, 3, 12, -12)[i], an, 9.5, 1.7 * s, CRIM_PAL, LW['crimson'], 1.0)
        for i, h in enumerate(hits):
            a = f - h
            if 0 <= a <= 2:
                slash_line(c, g, x + (-10, 10, -2, 5)[i], y + (-6, 3, 12, -12)[i], (-0.75, 0.75, 0.2, -1.35)[i], 26, 3.6 * (1 - a / 3.0), GOLD_PAL, LG['gold'], 1 - a / 4.0)
            burst(c, g, f, h, x + (-10, 10, -2, 5)[i], y + (-6, 3, 12, -12)[i], (ICE[0], ICE[1], ICE[2]), LICE, 9981 + i, arm=8, count=8, reach=9)
    else:
        a = f - boom; foe_sigil(c, g, x, y, t, r=9.0, hit=a)
        for i in range(4):
            slash_line(c, g, x, y, (-0.75, 0.75, 0.05, -1.5)[i], 40, 5.5 * (1 - a / 7.0), CRIM_PAL if i % 2 else GOLD_PAL, LW['crimson'], max(0.0, 1 - a / 7.0)) if a < 7 else None
        shatter_panes(c, g, f, boom, x, y, 9986, n=30, life=8, speed=4.6, size=5.0)
    burst(c, g, f, boom, x, y, HOT, LG['gold'], 9987, arm=34, count=34, reach=36); shake(c, g, 2 if f == boom else -2 if f == boom + 1 else 0, 1 if f in hits else 0); finish(c, g, t, 9988, ICE[1], KG['crim4'], LICE); return c, g


# ---------------------------------------------------------------------------------------- Cero Absoluto
def cero_absoluto_frame(f):
    t = f / FRAMES; c, g = blank(); frozen_lake(c, g, t); hit = 12; k = min(1.0, f / float(hit)) if f < 21 else (24 - f) / 3.0; tx = 44.0; cold = f >= hit and f < 22
    if k > 0.4:                                                        # frost coming in from the edges
        d = np.minimum(np.minimum(c.x, AW - 1 - c.x), np.minimum(c.y, AH - 1 - c.y)); fr = d < (k - 0.4) * 16 + 2 * np.sin(c.x * 0.9) + 2 * np.sin(c.y * 1.1); c.put(fr, ICE[1], 0.8); c.put(fr & (((c.x * 2 + c.y * 3) % 7) < 1), K['white']); g.add(fr, LICE, 0.16)
    for i, sx in enumerate((15, 73)):
        fy = 33.0; foe_sigil(c, g, sx, fy, t if not cold else 0, r=8.0)
        for j, kind in enumerate(('water', 'air', 'fire') if i == 0 else ('water', 'earth', 'air')):
            dup = 0.0 if f < 5 else min(1.0, (f - 5) / 3.0) if f < 22 else (24 - f) / 2.0; px, py = sx + (j - 1) * 8, fy - 14 + abs(j - 1) * 1.5; elem_glyph(c, g, px, py + 3.5 * dup, kind, 0.95); elem_glyph(c, g, px, py - 4.5 * dup, kind, 0.95) if dup > 0.1 else None
        if cold:
            ice_block(c, g, sx, fy + 2, 12.5, f, flash=0.8 * pop_of(f, hit), seed=7 + i)
        burst(c, g, f, hit, sx, fy, (ICE[0], ICE[1], ICE[2]), LICE, 9991 + i, arm=16, count=16, reach=18)
    tb = box(c, tx - 4, 6, tx + 4, 46) | c.disc(tx, 6, 4.4) | c.disc(tx, 51, 8); c.put(outline_mask(tb), K['ink']); c.put(tb, hexc('#dcecff')); c.put(tb & ~erode(tb), hexc('#7aa4d8')); inn = box(c, tx - 2, 7, tx + 2, 46) | c.disc(tx, 51, 5.6); c.put(inn, hexc('#1a2a4a')); lv = lerp(12, 46, ease_in_out(k)); li = inn & (c.y >= lv); hotc = KG['crim4'] if k < 0.5 else ICE[2]; c.put(li, hotc); c.put(li & (c.x < tx - 0.5), KG['crim5'] if k < 0.5 else ICE[1]); g.add(li, LW['crimson'] if k < 0.5 else LICE, 0.8)
    for q in range(7):
        c.put(box(c, tx + 5, 11 + q * 5, tx + (8 if q % 2 == 0 else 6), 11 + q * 5), K['white'])
    number(c, g, '0', tx, 51, 1, 1.0, (K['white'], K['white'], ICE[3], ICE[4])) if cold else None
    snowfall(c, g, t, count=26, seed=9994); finish(c, g, t, 9995, K['white'], ICE[1], LICE); return c, g


# ---------------------------------------------------------------------------------------- Tinta de Oro
def tinta_de_oro_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); tb = box(c, 0, 52, AW, 63); c.put(tb, hexc('#3a2218')); c.put(box(c, 0, 52, AW, 52), hexc('#8a5636')); x, y, w, h = 52.0, 30.0, 21, 25; pg = (np.abs(c.x - x) <= w + 0.6 * np.sin(c.y * 0.5)) & (np.abs(c.y - y) <= h); c.put(outline_mask(pg), K['ink']); c.put(pg, hexc('#f4ead0')); c.put(pg & ~shift(pg, -1, -1), hexc('#c4b088')); gl = 0.0 if f < 11 else min(1.0, (f - 11) / 6.0) if f < 21 else (24 - f) / 3.0
    for r in range(6):
        yy = y - 18 + r * 7; ln = (np.abs(c.y - yy - 0.8 * np.sin(c.x * 1.1 + r)) <= 0.7) & (c.x > x - 16) & (c.x < x + 15 - (r * 5) % 9); c.put(ln, hexc('#8a6a9a') if gl < 0.5 else GOLD[2])
    if gl > 0:                                                         # the gold runs over the page from that line
        fr = np.hypot((c.x - x) * 0.8, c.y - (y + 3)) + 2 * np.sin(c.x * 0.8) + 2 * np.sin(c.y * 0.9); gd = pg & (fr <= gl * 36); ed = gd & (fr > gl * 36 - 3); c.put(gd, HOT[1]); c.put(gd & ((c.x + c.y) % 9 < 2.5), hexc('#ffdf8a')); c.put(ed, HOT[0]); g.add(gd, LG['gold'], 0.22); g.add(ed, LG['gold'], 1.2)
        for r in range(6):
            yy = y - 18 + r * 7; ln = (np.abs(c.y - yy - 0.8 * np.sin(c.x * 1.1 + r)) <= 0.7) & (c.x > x - 16) & (c.x < x + 15 - (r * 5) % 9) & gd; c.put(ln, hexc('#7a4a12'))
        gold_star(c, g, x, y, 7 * gl + 2.5 * pop_of(f, 17)) if gl > 0.7 else None
    u = 0.0 if f < 4 else min(1.0, (f - 4) / 6.0); wl = (np.abs(c.y - (y + 3) - 1.3 * np.sin(c.x * 0.8)) <= 1.1) & (c.x >= x - 16) & (c.x <= x - 16 + 32 * u)
    if 4 <= f < 21:
        c.put(dilate(wl) & ~wl, hexc('#8a5a1e')); c.put(wl, HOT[1]); c.put(wl & ((c.x % 3) < 1), HOT[0]); g.add(wl, LG['gold'], 1.3)
    ix, iy = 15.0, 47.0; jr = c.disc(ix, iy, 7.5) | box(c, ix - 3, iy - 11, ix + 3, iy - 5) | box(c, ix - 4, iy - 13, ix + 4, iy - 11); c.put(outline_mask(jr), K['ink']); c.put(jr, hexc('#4a5a8a')); ink = jr & (c.y > iy - 4); c.put(ink, HOT[1]); c.put(ink & (c.x < ix - 2), HOT[0]); c.put(c.disc(ix - 4, iy - 3, 1.2), K['white']); g.add(ink, LG['gold'], 0.8)
    if f < 3 or f >= 22:
        qx, qy = ix, iy - 8
    elif f < 4:
        qx, qy = 26, 30
    elif f <= 10:
        qx, qy = x - 16 + 32 * u, y + 3
    else:
        q = ease_in_out(min(1.0, (f - 10) / 11.0)); qx, qy = lerp(x + 16, ix, q), lerp(y + 3, iy - 8, q) - 26 * math.sin(q * math.pi)
    quill(c, g, qx, qy, -0.95, cols=GOLD, s=1.15); burst(c, g, f, 17, x, y, HOT, LG['gold'], 9998, arm=26, count=22, reach=28); finish(c, g, t, 9999, HOT[1], VIO[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Cóctel
def coctel_frame(f):
    t = f / FRAMES; c, g = blank(); swamp_night(c, g, t); x, y = 44.0, 24.0; drops = (2, 5, 8, 11); boom = 14; n = sum(f >= h for h in drops); lv = (0.28 + 0.18 * n) if f < 21 else lerp(1.0, 0.28, (f - 20) / 4.0); gm = (c.y >= y) & (c.y <= y + 20) & (np.abs(c.x - x) <= 22 - (c.y - y) * 1.05); st = box(c, x - 1, y + 20, x + 1, y + 34) | (np.hypot((c.x - x) / 11.0, (c.y - y - 35) / 2.4) <= 1); m = gm | st; c.put(outline_mask(m), K['ink']); c.put(m, hexc('#cfe4e8'), 0.25); c.put(st, hexc('#a8c8d8')); c.put(st & (c.x < x), K['white']); top = y + 20 - 18.5 * lv; lq = gm & (c.y >= top + 0.8 * np.sin(c.x * 0.6 + f * 0.9)) & (np.abs(c.x - x) <= 20.5 - (c.y - y) * 1.05); c.put(lq, TOXIN[1]); c.put(lq & (c.y > top + 7), TOXIN[2]); c.put(lq & (c.y < top + 1.6), TOXIN[0]); g.add(lq, LT, 0.4 + 0.1 * n)
    for k in range(6):
        yy = lerp(y + 18, top, (t * 2 + k * 0.17) % 1); b = np.abs(np.hypot(c.x - (x - 8 + (k * 5) % 17), c.y - yy) - 1.3) <= 0.5; c.put(b & lq, TOXIN[0])
    c.put(gm & ~erode(gm) & (c.y > y), K['white'], 0.7)
    for i, h in enumerate(drops):                                      # each of its other ills goes in
        sx = x + (-15, 13, -6, 7)[i]; hx, hy = (14, 36, 58, 76)[i], 9; a = f - h
        if a < -2 or f >= 21:
            ill(c, g, hx, hy, (1, 2, 3, 0)[i], 0.95)
        elif a <= 0:
            u = (a + 3) / 3.0; ill(c, g, lerp(hx, sx, u), lerp(hy, top, u * u), (1, 2, 3, 0)[i], 0.95)
        burst(c, g, f, h, sx, top, TOXIN, LT, 10001 + i, arm=9, count=11, reach=10, gravity=0.12)
    if boom <= f < 21:                                                 # and it runs over
        a = f - boom
        for sg in (-1, 1):
            d = min(1.0, a / 4.0) * 26; q = (np.abs(c.x - (x + sg * 21.5) + sg * (c.y - y) * 0.95) <= 1.6) & (c.y >= y - 1) & (c.y <= y + d * 0.75); c.put(dilate(q) & ~q & (c.y > y), K['ink']); c.put(q, TOXIN[1]); g.add(q, LT, 0.9)
        number(c, g, 'x4', x, 9, 3, 0.5 + pop_of(f, boom), TOXIN); sparks(c, g, f, boom, x, y, 10006, 22, (1.0, 2.8), 8, TOXIN, LT, gravity=0.14, spread=(math.pi * 1.1, math.pi * 1.9))
    burst(c, g, f, boom, x, y + 2, TOXIN, LT, 10007, arm=26, count=18, reach=28); finish(c, g, t, 10008, TOXIN[0], VIO[0], LT); return c, g


# ---------------------------------------------------------------------------------------- Pulso Venenoso
def pulso_venenoso_frame(f):
    t = f / FRAMES; c, g = blank(); swamp_night(c, g, t); beats = (1, 6, 11, 16); foes = ((15, 24), (44, 19), (73, 24)); big = f >= 16 and f < 22; a16 = f - 16
    hd = f / 24.0 * 100 - 6; yy = np.full((AH, AW), 48.0)
    for j, bx in enumerate((9, 30, 51, 72)):                           # four beats of a pulse
        am = 7.0 if j < 3 else 15.0; d = c.x - bx; yy = yy - am * np.exp(-((d - 1.5) / 1.4) ** 2) + am * 0.55 * np.exp(-((d - 5) / 1.4) ** 2) - 2 * np.exp(-((d + 4) / 1.8) ** 2)
    pv = np.roll(yy, 1, axis=1); lo, hi = np.minimum(yy, pv) - 0.7, np.maximum(yy, pv) + 0.7; ln = (c.y >= lo) & (c.y <= hi); ln[:, 0] = False; dst = (hd - c.x) % 100; c.put(ln, TOXIN[3], 0.9); fr = ln & (dst < 55); c.put(fr, TOXIN[2]); c.put(ln & (dst < 30), TOXIN[1]); c.put(ln & (dst < 8), TOXIN[0]); g.add(ln & (dst < 40), LT, 0.9)
    xh = int(max(0, min(AW - 1, hd))); dt = c.disc(hd, float(yy[0, xh]), 2.6); c.put(dt, K['white']); g.add(dt, LT, 1.6)
    for i, (fx, fy) in enumerate(foes):
        foe_sigil(c, g, fx, fy, t, r=9.0, hit=a16 if big else -99); ill(c, g, fx, fy - 12.5 if i != 1 else fy - 11, 0, 0.75, lit=0.5 + 0.6 * max(pop_of(f, b, 3) for b in beats))
        if big:
            q = c.disc(fx, fy, 10 + a16) & (((c.x + c.y) % 2) < 1); c.put(q, TOXIN[1], 0.7 * (1 - a16 / 6.0)); g.add(q, LT, 0.9 * (1 - a16 / 6.0))
        burst(c, g, f, 16, fx, fy, TOXIN, LT, 10011 + i, arm=18, count=20, reach=18)
    for j, b in enumerate(beats):
        on = f >= b and f < 22; m = box(c, 29 + j * 9, 57, 33 + j * 9, 62); c.put(outline_mask(m), K['ink']); c.put(m, TOXIN[1] if on else STONE[1]); c.put(m & (c.y < 58), TOXIN[0] if on else STONE[2]); g.add(m, LT, 0.6 if on else 0)
    finish(c, g, t, 10015, TOXIN[0], VIO[0], LT); return c, g


# ---------------------------------------------------------------------------------------- Daga Madre / Daga Maestra
def master_dagger(c, g, x, y, ang, s=1.0, lit=0.5, a=1.0):
    """The great dagger: a leaf of a blade with five gems in it, one for each small one. (x, y) = its guard."""
    co, si = math.cos(ang), math.sin(ang); u, v = ((c.x - x) * co + (c.y - y) * si) / s, (-(c.x - x) * si + (c.y - y) * co) / s; w = np.where(u < 12, 4.0 + 1.6 * np.sin(np.clip(u, 0, 12) / 12 * math.pi / 2), 5.6 * np.clip((40 - u) / 28.0, 0, 1) ** 0.75); b = (u >= 1) & (u <= 40) & (np.abs(v) <= w); gd = (np.abs(u - np.abs(v) * 0.32) <= 1.7) & (np.abs(v) <= 11); gr = (u >= -11) & (u < -1) & (np.abs(v) <= 1.8); po = np.hypot(u + 13, v) <= 3; m = b | gd | gr | po; c.put(outline_mask(m), K['ink'], a); c.put(b, K['steel2'], a); c.put(b & (v < 0), K['steel4'], a); c.put(b & (np.abs(v) > w - 1.1), K['white'], a); c.put(b & (np.abs(v) < 0.6), VIO[1], a); c.put(gd | po, GOLD[1], a); c.put((gd | po) & (v < 0), HOT[0], a); c.put(gr, K['grip2'], a); c.put(gr & (((u + 20) % 3) < 1), K['grip0'], a); g.add(b, L['violet'], 0.30 * lit * a)
    for k in range(5):
        q = np.abs(u - 6 - k * 6) + np.abs(v) <= 2.2; c.put(q, VIO[1], a); c.put(np.abs(u - 6 - k * 6) + np.abs(v) <= 1.0, K['white'], a); g.add(q, L['violet'], 1.1 * lit * a)
    return m


def daga_madre_frame(f):
    t = f / FRAMES; c, g = blank(); blade_hall(c, g, t); x, y = 44.0, 49.0; ang = -math.pi / 2; joins = (2, 5, 8, 11, 14); n = sum(f >= j for j in joins); al = 1.0 if f < 21 else (24 - f) / 3.0; full = f >= 14
    if not full:                                                       # the shape of what they will be
        c2, g2 = blank(); m = master_dagger(c2, g2, x, y, ang, 1.05); e = m & ~erode(m); c.put(e & (((c.x + c.y) % 2) < 1), VIO[1], 0.8); g.add(e, L['violet'], 0.35)

        if n:
            q = m & (c.y > 60 - n * 11); c.put(q, VIO[2], 0.35 + 0.1 * n); g.add(q, L['violet'], 0.12 * n)
    for i, j in enumerate(joins):
        a = f - j; sg = -1 if i % 2 == 0 else 1; sx, sy = x + sg * 31, 14 + i * 9; tx, ty = x, y - 6 - i * 6.5
        if a < 0 and f < 21:
            u = max(0.0, (a + 3) / 3.0); an = lerp(-math.pi / 2, math.pi if sg > 0 else 0.0, min(1.0, u * 2)); dagger(c, g, lerp(sx, tx + sg * 6, u * u), lerp(sy, ty, u * u) + 5 * (1 - u), an, 0.4, t)
        burst(c, g, f, j, tx, ty, VIO, L['violet'], 10021 + i, arm=9, count=8, reach=10)
    if full:
        master_dagger(c, g, x, y - 1.5 * math.sin((f - 14) * 0.5), ang, 1.05 + 0.12 * pop_of(f, 14), 0.8 + 0.8 * pop_of(f, 14), al)
    burst(c, g, f, 14, x, 28, HOT, LG['gold'], 10027, arm=30, count=28, reach=30); finish(c, g, t, 10028, VIO[0], GOLD[0], L['violet']); return c, g


def daga_maestra_frame(f):
    t = f / FRAMES; c, g = blank(); blade_hall(c, g, t); foes = ((22, 19), (46, 33), (70, 47)); hs = (7, 8, 9)
    for i, (fx, fy) in enumerate(foes):
        foe_sigil(c, g, fx, fy, t, r=9.0, hit=f - hs[i])
    if f < 5:
        master_dagger(c, g, 12 - 1.6 * f, 11 - f, 0.53, 0.8, 0.6 + 0.2 * f)
    elif f < 11:
        u = (f - 5) / 5.0; x, y = lerp(6, 84, u), lerp(8, 54, u)
        for k in (2, 1):
            master_dagger(c, g, x - k * 9, y - k * 5.3, 0.53, 0.95, 0.5, 0.35 / k)
        master_dagger(c, g, x, y, 0.53, 0.95, 1.5)
    if 6 <= f < 17:                                                    # the cut it leaves
        a = f - 7; slash_line(c, g, 45, 32, 0.53, 54, 5.5 * (1 - max(0, a) / 10.0), (VIO[2], VIO[1], VIO[0], K['white']), L['violet'], 1 - max(0, a) / 11.0)
    if f >= 18:
        u = ease_out((f - 17) / 6.0); master_dagger(c, g, lerp(-24, 12, u), lerp(-10, 11, u), 0.53, 0.8, 0.6)
    for i, (fx, fy) in enumerate(foes):
        burst(c, g, f, hs[i], fx, fy, VIO if i % 2 else HOT, L['violet'], 10031 + i, arm=18, count=18, reach=18)
    shake(c, g, 1 if f == 8 else -1 if f == 9 else 0, 1 if f == 8 else 0); finish(c, g, t, 10035, VIO[0], GOLD[0], L['violet']); return c, g


# ---------------------------------------------------------------------------------------- Igualar
def igualar_frame(f):
    t = f / FRAMES; c, g = blank(); standing_stones(c, g, t); hs = (16.0, 38.0, 9.0); hit = 5; u = 0.0 if f < hit else min(1.08, grow(f - hit, 6)) if f < 20 else 1 - ease_in_out((f - 20) / 4.0); pal = ((KG['crim5'], KG['crim3'], KG['crim2']), (hexc('#bfeaff'), hexc('#4aa0e8'), hexc('#1f4a8a')), (hexc('#d8ffb0'), hexc('#6cd860'), hexc('#2a8a3e'))); li = (LW['crimson'], LB, LT)
    for i in range(3):
        x = 17 + i * 27; h = lerp(hs[i], 38.0, u); p = c.poly([(x - 9, 58), (x + 9, 58), (x + 9, 58 - h), (x - 9, 58 - h)]); c.put(outline_mask(p), K['ink']); c.put(p, pal[i][1]); c.put(p & (c.x < x - 4), pal[i][0]); c.put(p & (c.x > x + 4), pal[i][2]); c.put(p & (c.y < 58 - h + 2), pal[i][0]); c.put(p & (((58 - c.y) % 8) < 1), pal[i][2]); g.add(p, li[i], 0.22 + 0.4 * pop_of(f, hit + 4)); y = 58 - h - 7; s = 1 + 0.25 * pop_of(f, hit + 4)
        if i == 0:                                                     # Fuerza
            m = np.zeros((AH, AW), bool)
            for q in range(2):
                m |= dilate(c.line(x - 5, y + 3 - q * 5 + 1, x, y - 2 - q * 5 + 1) | c.line(x, y - 2 - q * 5 + 1, x + 5, y + 3 - q * 5 + 1)) & (np.abs(c.x - x) < 6)
        elif i == 1:                                                   # Destreza
            m = (np.abs(c.x - x) <= 5.4 * s) & (c.y >= y - 5.5 * s) & (c.y <= y + 6 * s - np.abs(c.x - x) * 1.1)
        else:                                                          # Suerte
            m = np.zeros((AH, AW), bool)
            for q in range(4):
                an = math.pi / 4 + q * math.pi / 2; m |= c.disc(x + math.cos(an) * 3.3 * s, y + math.sin(an) * 3.3 * s, 2.8 * s)
        c.put(outline_mask(m), K['ink']); c.put(m, pal[i][1]); c.put(m & ~shift(m, 1, 1), pal[i][0]); g.add(m, li[i], 0.8)
    l = (np.abs(c.y - 20) < 0.7) & (((c.x + f) % 4) < 2); c.put(l, HOT[0]); g.add(l, LG['gold'], 0.9)
    for i in (0, 2):
        burst(c, g, f, hit + 4, 17 + i * 27, 20, HOT, LG['gold'], 10041 + i, arm=16, count=16, reach=18)
    finish(c, g, t, 10045, GOLD[0], VIO[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Reglas Nuevas
def reglas_nuevas_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); i = f // 6; a = f % 6; x, y = 44.0, 31.0; w = (0.25, 0.75, 1.0, 1.0, 1.0, 0.7)[a]; hw = 19.0 * w; m = (np.abs(c.x - x) <= hw) & (c.y <= y + 25) & ((c.y >= y - 8) | (np.hypot((c.x - x) / max(0.2, w), c.y - (y - 6)) <= 19)); c.put(outline_mask(m), K['ink']); c.put(m, STONE[2]); c.put(m & ~shift(m, 2, 2), STONE[3]); c.put(m & ~shift(m, -2, -2), STONE[1]); c.put(erode(erode(erode(m))) & ~erode(erode(erode(erode(m)))), STONE[1]); lit = 1.0 if a in (2, 3) else 0.6; ci = (CYA, VIO, HOT, BLUE)[i]; lg = (L['cyan'], L['violet'], LG['gold'], LB)[i]
    if w > 0.6:
        lx = (c.x - x) / w; ly = c.y - y
        if i == 0:                                                     # your cards cost 0
            s = (np.hypot(lx / 8.0, (ly - 1) / 11.5) <= 1) & (np.hypot(lx / 4.2, (ly - 1) / 7.4) > 1)
        elif i == 1:                                                   # everything twice
            s = ((np.abs(lx + 4) <= 6) & (np.abs(ly + 2) <= 9)) & ~((np.abs(lx + 4) <= 4) & (np.abs(ly + 2) <= 7)) | ((np.abs(lx - 4) <= 6) & (np.abs(ly - 5) <= 9))
        elif i == 2:                                                   # Multi at ×4
            s = np.zeros((AH, AW), bool)
        else:                                                          # your shield strikes too
            s = (np.abs(lx) <= 9) & (ly >= -8) & (ly <= 13 - np.abs(lx) * 1.1); bl = (np.abs(lx) <= 1.6) & (ly > -17) & (ly < 9) | ((np.abs(ly - 2) <= 1.2) & (np.abs(lx) <= 5)); s = (s & ~dilate(bl)) | bl
        if i == 2:
            multi(c, g, 4, x, y + 2, 3 if w == 1 else 2, 1.0 * lit)
        else:
            c.put(dilate(s) & ~s & m, K['ink']); c.put(s, ci[1]); c.put(s & ~shift(s, 1, 1), ci[0]); g.add(s, lg, 0.9 * lit)
    r = np.abs(np.hypot((c.x - x) / 1.35, c.y - y) - 28); q = (r <= 0.7) & (((np.arctan2(c.y - y, c.x - x) * 6 + t * 2 * math.pi) % 2) < 1.2); c.put(q, ci[1], 0.8); g.add(q, lg, 0.7)
    for k in range(4):
        on = k == i; d = c.disc(20 + k * 16, 61, 1.8); c.put(outline_mask(d), K['ink']); c.put(d, HOT[1] if on else STONE[1]); g.add(d, LG['gold'], 0.9 if on else 0)
    burst(c, g, f, i * 6 + 2, x, y, ci if len(ci) == 3 else HOT, lg, 10051 + i, arm=14, count=12, reach=26); finish(c, g, t, 10055, ci[1], GOLD[0], lg); return c, g


# ---------------------------------------------------------------------------------------- Tabla de Multiplicar
def tabla_de_multiplicar_frame(f):
    t = f / FRAMES; c, g = blank(); night(c, g, t, '#141020', '#201a30', '#2e2440', '#2a1a18', 55); slate(c, g, 44, 30, 38, 25); wh = hexc('#eef4ff')
    for r in range(4):
        y = 11 + r * 12.8; b = 1 + r * 4; a = f - b; on = a >= 0 and f < 22; ill(c, g, 14, y, r, 0.92); d = digits(c, 'x2', 29, y, 2)
        c.put(d, wh, 0.9 if on else 0.35); e = box(c, 39, y - 2, 44, y - 2) | box(c, 39, y + 1, 44, y + 1); c.put(e, wh, 0.9 if on else 0.35)
        if on:
            k = min(1.15, grow(a + 1, 3)); ill(c, g, 56, y, r, 0.92 * k, lit=0.5 + pop_of(f, b)); ill(c, g, 71, y, r, 0.92 * k, lit=0.5 + pop_of(f, b))
        burst(c, g, f, b, 63, y, ((TOXIN[0], TOXIN[1], TOXIN[2]), WARM, VIO, CRIM)[r], (LT, LG['ember'], L['violet'], LW['crimson'])[r], 10061 + r, arm=12, count=10, reach=15)
    q = min(3, max(0, (f - 1) // 4)); px, py = 80 + 2 * math.sin(f * 1.7), 14 + q * 12.8; ch = dilate(c.line(px, py, px + 5, py + 7)); c.put(outline_mask(ch), K['ink']); c.put(ch, K['white']); finish(c, g, t, 10066, wh, TOXIN[0], LT); return c, g


# ---------------------------------------------------------------------------------------- Espejo de Males
def espejo_de_males_frame(f):
    t = f / FRAMES; c, g = blank(); mirror_hall(c, g, t); hx, hy, fx, fy, mx = 14.0, 34.0, 72.0, 32.0, 42.0; life_heart(c, g, hx, hy, 1.3, 1.0, beat=0.4 if f % 8 == 0 else 0.0); foe_sigil(c, g, fx, fy, t, r=9.5, hit=f - 12 if f < 20 else -99); fr = np.hypot((c.x - mx) / 10.5, (c.y - 31) / 26.0) <= 1; gl = np.hypot((c.x - mx) / 7.5, (c.y - 31) / 22.5) <= 1; c.put(outline_mask(fr), K['ink']); c.put(fr, GOLD[1]); c.put(fr & (c.x + c.y * 0.4 < mx + 8), GOLD[0]); c.put(fr & (c.x > mx + 5), GOLD[2]); c.put(gl, hexc('#2a2a5a')); c.put(gl & (c.y < 24), hexc('#4a4a8a')); c.put(gl & (np.abs(c.x - mx + (c.y - 31) * 0.4) < 2.2), hexc('#9aa8e8')); c.put(gl & (np.abs(c.x - mx - 5 + (c.y - 31) * 0.4) < 0.7), hexc('#9aa8e8')); hits = (4, 6, 8); pp = max(pop_of(f, h, 3) for h in hits); g.add(gl, L['violet'], 0.3 + 0.9 * pp)
    for i, h in enumerate(hits):
        kind = (0, 1, 3)[i]; an = -math.pi / 2 + (i - 1) * 1.15; sx, sy = hx + math.cos(an) * 15, hy + math.sin(an) * 18; a = f - h; my = 20 + i * 11
        if a <= -3 or f >= 21:
            ill(c, g, max(6.0, sx), sy + math.sin(t * 4 * math.pi + i), kind, 0.95, a=1.0 if f < 21 else (f - 20) / 4.0)
        elif a <= 0:
            u = (a + 3) / 3.0; ill(c, g, lerp(max(6.0, sx), mx, u), lerp(sy, my, u), kind, 0.95)
        if a >= 1 and f < 22:
            u = ease_out(min(1.0, a / 5.0))
            for sg in (-1, 1):
                q = -math.pi / 2 + (i - 1) * 2.1 + sg * 0.42; tx, ty = fx + math.cos(q) * 14, fy + math.sin(q) * 20; ill(c, g, lerp(mx, tx, u), lerp(my, ty, u), kind, 0.95, lit=0.5 + (1 - u))
        burst(c, g, f, h, mx, my, VIO, L['violet'], 10071 + i, arm=10, count=9, reach=11)
    finish(c, g, t, 10076, VIO[0], TOXIN[0], L['violet']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v) and v.__module__ == __name__}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
