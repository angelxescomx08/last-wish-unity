"""Animated pixel-art illustrations for the mage's one-of-a-kind cards (Domain UniqueContent; 88x64, 24 frames at 12 fps,
seamless loop). See unique_art.py for the shared bits and docs/art-style.md for the vocabulary.
  cometa_lejano          Cometa Lejano (dentro de 2 turnos, 24 de daño): a far star falls closer while the two turn marks over
                         a sigil go out one by one, and then it lands.
  runa_trampa            Runa Trampa (la próxima vez que ataque recibe 14): a sigil charges with its sword in front, steps on a
                         rune on the floor and a column of violet light bursts under it.
  envolverse_en_llamas   Envolverse en Llamas (el primero que te golpee recibe 9): his cloak burns without burning; an arrow
                         turns to ash in it and a tongue of fire answers the archer.
  cadena_arcana          Cadena Arcana (comparten la mitad del daño y los elementos): two sigils on one chain of light; the blow
                         on one runs along the links and lands, smaller, on the other; then the same with a flame.
  bolsillo_dimensional   Bolsillo Dimensional (guarda tu mano: vuelve el próximo turno): a whirlpool swallows a fan of cards,
                         folds into a point, opens again and gives them back.
  desbordar              Desbordar (gasta tu maná: cada uno, 5 a todos y otro elemento): a great mana crystal overflows four
                         times, each wave in the next element, over three sigils.
  familiar_de_ceniza     Familiar de Ceniza (cada turno aplica 1 de tu último elemento): a bird of ash swallows a flame, its
                         cracks light up and it spits the flame on a sigil.
  intercambio_astral     Intercambio Astral (se cambian el porcentaje de vida): the light of a full life bar and the dark of an
                         empty heart cross over an eight of stars and change places.
  volver_atras           Volver Atrás (tu vida vuelve a la de hace 2 turnos): the hands of a great clock run backwards and the
                         drops the heart lost climb back into it.
  libro_de_monstruos     Libro de Monstruos (aprende la acción de un enemigo): the ink of a sigil's attack runs into the pages of
                         a grimoire and comes out as a card.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, star4, outline_mask
from mage_art import sparks, ellipse_ring, flame
from warrior_art import shake
from rogue_pool_art import speed_lines
from rogue_pool_art_3 import card_rot, cloak_mask
from rogue_pool_art_4 import nebula
from rogue_pool_art_5 import power_ring, type_card, type_glyph, arcane_chamber
from rogue_pool_art_6 import hp_bar, clock_tower
from warrior_pool_art import foe_sigil, blood_drop, life_heart, heal_crosses, arrow_w, KW, LW
from warrior_pool_art_3 import iron_shrine
from mage_pool_art import (KG, LG, ELEM, lerp, elem_glyph, elem_pips, reaction_burst, smoke, wizard_tower,
                           night_badlands, arcane_hall, candle_crypt)
from mage_pool_art_2 import glyph_rune
from neutral_art import vortex
from unique_art import blank, finish, flash_star, CRIM, BLUE, LB

VIO = (K['violet4'], K['violet3'], K['violet1'])
CYA = (K['cyan4'], K['cyan3'], K['cyan1'])


# ---------------------------------------------------------------------------------------- Cometa Lejano
CL_FROM, CL_FOE, CL_HIT = (9.0, 7.0), (60.0, 42.0), 16
CL_TURNS = (5, 11)


def turn_pip(c, g, x, y, lit, a=1.0):
    """A turn still to wait: a tiny hourglass, lit or spent."""
    m = c.rect(x - 2, y - 3, x + 2, y - 3) | c.rect(x - 2, y + 3, x + 2, y + 3) | c.rect(x - 1, y - 2, x + 1, y - 2) | c.rect(x - 1, y + 2, x + 1, y + 2) | c.rect(x, y - 1, x, y + 1)
    c.put(dilate(m) & ~m, K['ink'], a)
    c.put(m, K['violet3'] if lit else K['violet0'], a)
    if lit:
        c.put(c.rect(x, y - 1, x, y + 1), K['white'], a); g.add(m, L['violet'], 0.9 * a)


def cometa_lejano_frame(f):
    t = f / FRAMES
    c, g = blank()
    night_badlands(c, g, t, lava=0.0, moon=False)
    age = f - CL_HIT
    fx, fy = CL_FOE
    foe_sigil(c, g, fx, fy, t, r=8.5, hit=age if 0 <= age <= 7 else -99)
    for i, b in enumerate(CL_TURNS):                                  # two turns to wait
        x, y = int(fx) - 5 + i * 10, int(fy) - 17
        if f < b:
            turn_pip(c, g, x, y, True)
        elif f < CL_HIT or f >= 22:
            turn_pip(c, g, x, y, f >= 22, a=1.0 if f < CL_HIT else (f - 21) / 3.0)
        flash_star(c, g, f, b, x, y, 6, (K['violet4'], K['violet3']), L['violet'])
    far = f if f < CL_HIT else f - FRAMES                             # the star: far and slow, then all at once
    if f < CL_HIT or f >= 20:
        u = 0.0 if far < 0 else (far / CL_HIT) ** 3.2
        x, y = lerp(CL_FROM[0], fx, u), lerp(CL_FROM[1], fy, u)
        dx, dy = fx - CL_FROM[0], fy - CL_FROM[1]
        n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
        r = lerp(1.0, 5.2, u ** 0.6) * (1.0 if far >= 0 else (4 + far) / 4.0 + 0.25)
        tail = 5 + 34 * u ** 0.55
        for i in range(26, -1, -1):
            k = i / 26.0
            wob = math.sin(k * 9 - t * 6 * math.pi * 2) * 1.6 * k * u
            m = c.disc(x - ux * tail * k - uy * wob, y - uy * tail * k + ux * wob, max(0.35, r * (1 - k) ** 0.8))
            c.put(m, K['violet1'] if k > 0.7 else K['violet2'] if k > 0.42 else K['cyan2'] if k > 0.2 else K['cyan3'], 1.0 - 0.6 * k)
            g.add(m, L['violet'] if k > 0.4 else L['cyan'], 0.35 * (1 - k))
        core = c.disc(x, y, max(0.8, r * 0.75)); c.put(core, K['white']); g.add(c.disc(x, y, r + 1.5), L['cyan'], 0.6)
        if u < 0.15:
            star4(c, g, x, y, 4 + (f % 4 < 2), core=K['white'], col=K['cyan3'], edge=K['violet3'], light=L['cyan'])
    if 0 <= age <= 7:                                                 # it lands
        rr = 5 + age * 4.2
        ring = ellipse_ring(c, fx, fy + 3, rr, rr * 0.55, 1.1); k = 1 - age / 8.0
        c.put(ring, K['cyan3'], k); g.add(ring, L['cyan'], 1.1 * k)
        if age <= 2:
            ball = c.disc(fx, fy, (15, 12, 7)[age]); c.put(ball, K['cyan3'], (1.0, 0.7, 0.4)[age]); c.put(c.disc(fx, fy, (10, 6, 3)[age]), K['white']); g.add(ball, L['cyan'], 0.9)
        smoke(c, f, CL_HIT + 1, fx, fy + 6, count=6, life=6, seed=5103, spread=9, cols=(KG['smoke2'], KG['smoke3']))
    flash_star(c, g, f, CL_HIT, fx, fy, 20, (K['cyan4'], K['cyan3']), L['cyan'], 1.8)
    sparks(c, g, f, CL_HIT, fx, fy, 5101, 22, (1.2, 3.4), 7, (K['white'], K['cyan3'], K['violet2']), L['cyan'], gravity=0.16)
    finish(c, g, t, 5105, K['cyan3'], K['violet3'], L['cyan'])
    if age in (0, 1):
        shake(c, g, 1 if age == 0 else -1, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Runa Trampa
RT_AT, RT_STEP = (33.0, 48.0), 9


def runa_trampa_frame(f):
    t = f / FRAMES
    c, g = blank()
    candle_crypt(c, g, t)
    x, y = RT_AT
    age = f - RT_STEP
    armed = 1.0 if f <= RT_STEP else 0.0 if f < 17 else min(1.0, (f - 16) / 6.0)
    if armed > 0:                                                     # the rune on the floor: a circle and its sign, waiting
        pulse = 0.75 + 0.25 * math.sin(t * 4 * math.pi)
        power_ring(c, g, x, y, 17, 5.2, t, armed * pulse)
        sign = (np.abs((c.x - x) / 7.0) + np.abs((c.y - y) / 2.4) <= 1) & ~(np.abs((c.x - x) / 4.6) + np.abs((c.y - y) / 1.4) <= 1)
        sign |= (np.abs(c.y - y) <= 0.6) & (np.abs(c.x - x) <= 3)
        c.put(sign, K['violet3'], armed); g.add(sign, L['violet'], 0.9 * armed * pulse)
        if f < 6:
            glyph_rune(c, g, x, y - 17 + math.sin(t * 2 * math.pi) * 1.0, 0.0, s=0.9, gain=0.7)
    # the sigil: from the right, sword first; the light throws it back
    if f < 3:
        sx, sy = 74.0, 27.0
    elif f <= RT_STEP:
        u = ((f - 2) / (RT_STEP - 2)) ** 1.5
        sx, sy = lerp(74, x + 3, u), 27.0 + 6 * u
    elif f <= 14:
        u = ease_out((f - RT_STEP) / 5.0)
        sx, sy = lerp(x + 3, 70, u), lerp(33, 25, u) - math.sin(u * math.pi) * 7
    else:
        u = ease_in_out((f - 14) / 9.0)
        sx, sy = lerp(70, 74, u), lerp(25, 27, u)
    if 4 <= f <= RT_STEP:
        speed_lines(c, g, sx + 7, sy, -1, 0.1, 1, 5111 + f, count=5, spread=6, length=(5, 11))
    if -1 < age <= 6:                                                 # the column that was sleeping under the stone
        k = 1 - age / 7.0
        w = (12, 13, 11, 8, 6, 4, 2)[age]
        col = (np.abs(c.x - x) <= w) & (c.y <= y + 1)
        c.put(col, K['violet1'], 0.75 * k); c.put(col & (np.abs(c.x - x) <= w * 0.66), K['violet2'], 0.9 * k)
        c.put(col & (np.abs(c.x - x) <= w * 0.36), K['violet4'], k); c.put(col & (np.abs(c.x - x) <= w * 0.14), K['white'], k)
        g.add(col, L['violet'], 0.8 * k)
        for i in range(7):                                            # shreds of light climbing it
            yy = y - ((age * 9 + i * 13) % 52)
            m = c.rect(int(x - w + (i * 5) % (2 * w + 1)), int(yy) - 3, int(x - w + (i * 5) % (2 * w + 1)), int(yy))
            c.put(m, K['white'], k); g.add(m, L['violet'], k)
        ring = ellipse_ring(c, x, y, 9 + age * 5, 3 + age * 1.5, 0.9); c.put(ring, K['violet3'], k); g.add(ring, L['violet'], k)
    foe_sigil(c, g, sx, sy, t, r=8.0, hit=age if 0 <= age <= 8 else -99, a=1.0)
    if 1 <= f <= RT_STEP - 1 or f >= 20:                              # the attack it carries, broken by the rune
        k = 1.0 if f < 20 else (f - 19) / 5.0
        gl = type_glyph(c, sx - 13, sy, 'attack') | type_glyph(c, sx - 14, sy + 1, 'attack')
        c.put(dilate(gl) & ~gl, K['ink'], k); c.put(gl, KW['crim5'], k); g.add(gl, LW['crimson'], k)
    flash_star(c, g, f, RT_STEP, x + 2, y - 16, 16, (K['violet4'], K['violet3']), L['violet'], 1.7)
    sparks(c, g, f, RT_STEP, x, y - 10, 5113, 18, (1.0, 2.8), 7, VIO, L['violet'], gravity=0.08)
    finish(c, g, t, 5115, K['violet3'], KW['crim4'], L['violet'])
    if age == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Envolverse en Llamas
EL_AT, EL_FOE, EL_ARROW, EL_LASH, EL_HIT = (30.0, 11.0), (74.0, 22.0), 6, 11, 14


def envolverse_en_llamas_frame(f):
    t = f / FRAMES
    c, g = blank()
    arcane_chamber(c, g, t)
    x, y0 = EL_AT
    power_ring(c, g, x, 57, 22, 4.5, t, 0.9, col=KG['fire2'], light=LG['fire'])
    flare = 1.0 + (0.5 if EL_ARROW <= f <= EL_ARROW + 2 else 0.35 if EL_LASH - 1 <= f <= EL_LASH + 1 else 0.0)
    for i, (ox, oy, h, w) in enumerate(((-15, 57, 18, 5), (-8, 56, 25, 5.5), (0, 55, 28, 6), (8, 56, 25, 5.5), (15, 57, 18, 5))):       # fire behind it
        flame(c, g, x + ox, oy - 3, h * flare, w, t, 0.17 * i, gain=0.45, side=False, flicks=False)
    cloak, hood = cloak_mask(c, t, x, y0, 0.0)
    rim = dilate(cloak) & ~cloak
    c.put(rim, KG['fire3']); g.add(rim, LG['fire'], 0.8)
    c.put(cloak, K['vio2']); c.put(cloak & (c.x < x - 3), K['violet1']); c.put(cloak & (c.x > x + 6), K['vio1'])
    for i in range(4):                                                # folds
        fold = cloak & (np.abs((c.x - x) - (i - 1.5) * (c.y - y0) * 0.16 - math.sin(t * 4 * math.pi + i) * 0.8) < 0.6) & (c.y > y0 + 8)
        c.put(fold, K['vio3'] if i % 2 else K['violet0'])
    cowl = c.poly([(x - 9, y0 + 11), (x - 9, y0 + 2), (x - 4, y0 - 5), (x + 3, y0 - 7), (x + 8, y0 - 1), (x + 10, y0 + 6), (x + 9, y0 + 12), (x, y0 + 15)])
    c.put(dilate(cowl) & ~cowl & ~cloak, KG['fire3']); g.add(dilate(cowl) & ~cowl & ~cloak, LG['fire'], 0.8)
    c.put(cowl & (dilate(cowl) & ~erode(cowl)), K['vio3']); c.put(cowl, K['vio2']); c.put(cowl & (c.x < x - 4), K['violet1']); c.put(cowl & ~erode(cowl), K['vio3'])
    dark = ((c.x - x - 1.5) / 5.6) ** 2 + ((c.y - y0 - 5) / 6.4) ** 2 <= 1                     # nobody inside, only the dark
    c.put(dark, K['ink']); c.put(dilate(dark) & ~dark & cowl, K['violet0'])
    clasp = c.disc(x + 1, y0 + 15, 1.8); c.put(dilate(clasp) & ~clasp, K['ink']); c.put(clasp, KG['gold3']); g.add(clasp, LG['gold'], 0.6)
    hem = cloak & ~shift(cloak, 0, -2); c.put(hem, KG['fire3']); g.add(hem, LG['fire'], 0.9)          # the hem is embers
    for i, (ox, h, w, ph) in enumerate(((-12, 11, 3.4, 0.3), (-4, 9, 3.0, 0.6), (5, 10, 3.2, 0.1), (13, 12, 3.4, 0.8))):                # and in front
        flame(c, g, x + ox, 56, h * flare, w, t, ph, gain=0.6, side=False)
    for i in range(3):                                                # the 3 of Fuego he wears
        a = t * 2 * math.pi + i * 2 * math.pi / 3
        px, py = x + math.cos(a) * 19, 33 + math.sin(a) * 6
        if math.sin(a) > -0.2:
            elem_glyph(c, g, px, py, 'fire', s=1.1, gain=1.2, t=t)
    age, hit = f - EL_ARROW, f - EL_HIT
    sx, sy = EL_FOE
    foe_sigil(c, g, sx, sy, t, r=7.0, hit=hit if 0 <= hit <= 8 else -99)
    if 1 <= f < EL_ARROW:                                             # the first blow
        u = f / EL_ARROW
        ax, ay = lerp(sx - 6, x + 13, u), lerp(sy + 3, 31, u)
        speed_lines(c, g, ax + 6, ay, -1, 0.12, 1, 5121 + f, count=3, spread=2, length=(4, 8))
        arrow_w(c, g, ax, ay, math.atan2(31 - sy - 3, x + 13 - sx + 6))
    if 0 <= age <= 4:                                                 # it goes up in the flames
        m = c.disc(x + 13, 31, 5 - age); c.put(m, KG['fire4'], 1 - age / 5.0); c.put(c.disc(x + 13, 31, 2.6 - age * 0.5), K['white'], 1 - age / 5.0); g.add(m, LG['fire'], 0.9)
        smoke(c, f, EL_ARROW, x + 14, 28, count=4, life=6, seed=5123, spread=3, cols=(KG['smoke2'], KG['smoke3']))
    flash_star(c, g, f, EL_ARROW, x + 13, 31, 9, (KG['fire5'], KG['fire3']), LG['fire'])
    if EL_LASH <= f <= EL_HIT + 1:                                    # and the fire answers
        head = min(1.0, (f - EL_LASH + 1) / (EL_HIT - EL_LASH)); tail = 0.0 if f < EL_HIT else 0.5 * (f - EL_HIT + 1)
        for i in range(30):
            u = lerp(tail, head, i / 29.0)
            px, py = lerp(x + 13, sx - 4, u), lerp(31, sy, u) - math.sin(u * math.pi) * 9 + math.sin(u * 12 + f) * 1.2
            r = 0.8 + 2.4 * (i / 29.0)
            m = c.disc(px, py, r); c.put(m, KG['fire2']); c.put(c.disc(px, py, r * 0.66), KG['fire3'])
            if i > 14:
                c.put(c.disc(px, py, r * 0.36), KG['fire5'])
            g.add(m, LG['fire'], 0.25)
    flash_star(c, g, f, EL_HIT, sx - 3, sy, 12, (KG['fire5'], KG['fire3']), LG['fire'], 1.6)
    sparks(c, g, f, EL_HIT, sx - 3, sy, 5125, 14, (0.9, 2.5), 6, (KG['fire5'], KG['fire3'], KG['fire1']), LG['fire'], gravity=0.12)
    finish(c, g, t, 5127, KG['fire3'], K['violet3'], LG['ember'], n=9, gain=0.5)
    if hit == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Cadena Arcana
CA_A, CA_B = (18.0, 29.0), (70.0, 29.0)
CA_BLOW, CA_SHARE, CA_ELEM, CA_SHARE2 = 4, 9, 14, 19


def ca_at(u, t):
    """The chain hangs between the two sigils, swaying."""
    x = lerp(CA_A[0] + 8, CA_B[0] - 8, u)
    return x, lerp(CA_A[1], CA_B[1], u) + math.sin(u * math.pi) * (15 + math.sin(t * 2 * math.pi) * 1.2)


def cadena_arcana_frame(f):
    t = f / FRAMES
    c, g = blank()
    iron_shrine(c, g, t)
    (ax, ay), (bx, by) = CA_A, CA_B
    blow, share, el, share2 = f - CA_BLOW, f - CA_SHARE, f - CA_ELEM, f - CA_SHARE2
    foe_sigil(c, g, ax, ay, t, r=8.5, hit=blow if 0 <= blow <= 7 else -99)
    foe_sigil(c, g, bx, by, t + 0.3, r=8.5, hit=share if 0 <= share <= 5 else -99)
    n = 11
    bead = None
    if CA_BLOW < f <= CA_SHARE:
        bead = (f - CA_BLOW) / (CA_SHARE - CA_BLOW)
    if CA_ELEM < f <= CA_SHARE2:
        bead = 1 - (f - CA_ELEM) / (CA_SHARE2 - CA_ELEM)
    fire = f > CA_ELEM
    for i in range(n):                                                # links seen flat and edge-on by turns
        u = i / (n - 1)
        x, y = ca_at(u, t)
        x2, y2 = ca_at(min(1, u + 0.02), t); x1, y1 = ca_at(max(0, u - 0.02), t)
        an = math.atan2(y2 - y1, x2 - x1); co, si = math.cos(an), math.sin(an)
        lx, ly = (c.x - x) * co + (c.y - y) * si, -(c.x - x) * si + (c.y - y) * co
        if i % 2 == 0:
            m = ((lx / 3.4) ** 2 + (ly / 2.2) ** 2 <= 1) & ~((lx / 1.9) ** 2 + (ly / 0.8) ** 2 <= 1)
        else:
            m = (np.abs(lx) <= 3.0) & (np.abs(ly) <= 0.7)
        near = 0.0 if bead is None else max(0.0, 1 - abs(u - bead) * 4)
        c.put(dilate(m) & ~m, K['violet0']); c.put(m, K['violet2']); c.put(m & (ly < 0), K['violet3'])
        if near > 0.2:
            c.put(m, (KG['fire4'] if fire else K['cyan3']) if near < 0.8 else K['white'], min(1.0, near * 1.4))
        g.add(m, L['violet'], 0.55); g.add(dilate(m), LG['fire'] if fire else L['cyan'], near)
    for x, y in (ca_at(0, t), ca_at(1, t)):                           # the shackles
        m = c.disc(x, y, 2.2); c.put(dilate(m) & ~m, K['ink']); c.put(m, K['violet4']); g.add(m, L['violet'], 0.8)
    if f < CA_BLOW:                                                   # a bolt falls on one
        u = (f + 1) / (CA_BLOW + 0.0)
        px, py = lerp(34, ax + 1, u), lerp(-4, ay - 2, u)
        for i in range(10):
            m = c.disc(px + (34 - ax) * 0.045 * i, py - (ay + 4) * 0.045 * i, 2.6 - i * 0.22); c.put(m, K['cyan3'] if i < 4 else K['violet2']); g.add(m, L['cyan'], 0.3)
        c.put(c.disc(px, py, 1.7), K['white'])
    flash_star(c, g, f, CA_BLOW, ax, ay, 15, (K['cyan4'], K['cyan3']), L['cyan'], 1.6)
    sparks(c, g, f, CA_BLOW, ax, ay, 5131, 14, (0.9, 2.5), 6, CYA, L['cyan'], gravity=0.12)
    flash_star(c, g, f, CA_SHARE, bx, by, 9, (K['cyan4'], K['cyan3']), L['cyan'], 1.3)               # half of it on the other
    sparks(c, g, f, CA_SHARE, bx, by, 5133, 8, (0.7, 1.9), 5, CYA, L['cyan'], gravity=0.12)
    if 10 <= f < CA_ELEM:                                             # then a flame on that other one
        u = (f - 9) / (CA_ELEM - 9)
        elem_glyph(c, g, bx + 1, lerp(-4, by - 13, u), 'fire', s=1.6, gain=1.3, t=t)
    if CA_ELEM <= f <= 22:
        elem_pips(c, g, bx, by - 14, 'fire', 2, t, age=el, s=1.2, a=1.0 if f < 21 else 0.6)
    if f >= CA_SHARE2 and f <= 23:
        elem_pips(c, g, ax, ay - 14, 'fire', 1, t, age=share2, s=1.2, a=1.0 if f < 22 else 0.6)
    flash_star(c, g, f, CA_ELEM, bx, by - 13, 9, (KG['fire5'], KG['fire3']), LG['fire'])
    flash_star(c, g, f, CA_SHARE2, ax, ay - 13, 6, (KG['fire5'], KG['fire3']), LG['fire'])
    finish(c, g, t, 5135, K['violet3'], K['cyan3'], L['violet'])
    if blow == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Bolsillo Dimensional
BD_EYE = (44.0, 23.0)
BD_FOLD, BD_OPEN = 12, 14
BD_N = 5


def bd_slot(i):
    a = (i - (BD_N - 1) / 2.0) * 0.27
    return 44 + math.sin(a) * 46, 88 - math.cos(a) * 40, a


def bolsillo_dimensional_frame(f):
    t = f / FRAMES
    c, g = blank()
    nebula(c, g, t)
    ex, ey = BD_EYE
    if f < 2:
        r = 5.0 + f * 4
    elif f <= 9:
        r = 15.0 + math.sin(f * 1.3) * 0.7
    elif f <= BD_FOLD:
        r = 15.0 * (1 - (f - 9) / 3.6)
    elif f < BD_OPEN:
        r = 1.5
    elif f <= 21:
        r = 15.0 * ease_out(min(1.0, (f - BD_OPEN + 1) / 3.0))
    else:
        r = 15.0 - (f - 21) * 5.0
    if r > 2.5:
        halo_ = ellipse_ring(c, ex, ey, r + 2.5, (r + 2.5) * 0.84, 0.9)
        c.put(halo_, K['cyan2']); g.add(halo_, L['cyan'], 0.8)
        vortex(c, g, ex, ey, r, t if f < BD_FOLD else -t)
    else:                                                             # folded away: a knot of light
        m = c.disc(ex, ey, 2.0); c.put(m, K['white']); g.add(c.disc(ex, ey, 4), L['violet'], 1.2)
        star4(c, g, ex, ey, 7, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
    order = (2, 1, 3, 0, 4)
    for i in range(BD_N):
        k = order.index(i)
        x, y, a = bd_slot(i)
        go, back = 2 + k, BD_OPEN + 1 + k
        if f < go or f >= back + 5:
            u = 0.0
        elif f < go + 4:
            u = ((f - go + 1) / 4.0) ** 1.4
        elif f < back:
            continue
        else:
            u = 1 - ease_out((f - back + 1) / 5.0)
        if u >= 0.97:
            continue
        sw = u * 2.4                                                  # they spiral in and out
        px = lerp(x, ex, u) + math.sin(sw * math.pi) * 9 * u; py = lerp(y, ey, u) - math.sin(u * math.pi) * 4
        if u > 0:
            for j in range(1, 4):
                m = c.disc(lerp(px, x, 0.1 * j), lerp(py, y, 0.1 * j), 1.4 - 0.3 * j); c.put(m, K['cyan2'], 0.7); g.add(m, L['cyan'], 0.5)
        card_rot(c, g, px, py, a + sw * 2.2, size=1.75 * (1 - 0.72 * u), lit=min(1.0, u * 1.5 + 0.15))
        if f == back + 4:
            star4(c, g, x, y - 8, 4, core=K['white'], col=K['cyan3'], edge=K['cyan2'], light=L['cyan'])
    flash_star(c, g, f, BD_FOLD, ex, ey, 11, (K['violet4'], K['violet3']), L['violet'], 1.5)
    flash_star(c, g, f, BD_OPEN, ex, ey, 14, (K['cyan4'], K['cyan3']), L['cyan'], 1.5)
    sparks(c, g, f, BD_OPEN, ex, ey, 5141, 14, (0.9, 2.4), 6, (K['white'], K['violet3'], K['cyan2']), L['violet'], gravity=0.03)
    finish(c, g, t, 5143, K['violet3'], K['cyan3'], L['violet'])
    return c, g


# ---------------------------------------------------------------------------------------- Desbordar
DB_AT = (22.0, 34.0)
DB_WAVES = ((2, 'fire'), (7, 'water'), (12, 'earth'), (17, 'air'))
DB_FOES = ((60.0, 13.0), (75.0, 32.0), (60.0, 51.0))


def desbordar_frame(f):
    t = f / FRAMES
    c, g = blank()
    arcane_hall(c, g, t)
    x, y = DB_AT
    spent = sum(1 for b, _ in DB_WAVES if f >= b)
    level = 1.0 - spent * 0.25 if f < 20 else lerp(0.0, 1.0, (f - 19) / 5.0)
    burst = min((f - b) % FRAMES for b, _ in DB_WAVES)
    kind = [k for b, k in DB_WAVES if f >= b][-1] if spent else 'air'
    ramp, light = ELEM[kind]
    # the crystal: glass outside, mana inside, lower after each wave
    s = 1.0 + (0.1 if burst == 0 else 0.0)
    m = np.abs(c.x - x) / (9.5 * s) + np.abs(c.y - y) / (21.0 * s) <= 1
    c.put(dilate(m) & ~m, K['ink'])
    c.put(m, hexc('#16264a')); c.put(m & (c.x < x), hexc('#203768'))
    top = y + 21 - 42 * level + math.sin(t * 4 * math.pi) * 0.5
    fill = erode(m) & (c.y > top)
    c.put(fill, hexc('#2f6fd0')); c.put(fill & (c.x < x), hexc('#5aa2ff')); c.put(fill & (c.x < x - 3) & (np.abs(c.y - y) < 12), hexc('#bfe0ff'))
    c.put(fill & (c.y < top + 1.2), K['white']); g.add(fill, LB, 0.45)
    c.put(m & ~erode(m) & (c.x < x), hexc('#bfe0ff')); c.put(m & ~erode(m) & (c.x > x), hexc('#5aa2ff'))
    c.put(c.line(x, y - 20, x, y + 20) & m, hexc('#8fc4ff'), 0.6)
    g.add(m & ~erode(m), LB, 0.6)
    for i, (b, k) in enumerate(DB_WAVES):                             # the four waves, each in its element
        a = f - b
        rp, lt = ELEM[k]
        if 0 <= a <= 6:
            rr = 8 + a * 9.5
            dist = np.hypot(c.x - x, (c.y - y) * 1.05)
            wave = (np.abs(dist - rr) <= 1.5 - a * 0.12) & (c.x > x - 8)
            c.put(wave, rp[3], 1 - a / 8.0); c.put(wave & (np.abs(dist - rr) <= 0.6), rp[4], 1 - a / 8.0); g.add(wave, lt, 1.1 * (1 - a / 8.0))
            back = (np.abs(dist - rr + 3) <= 1.0) & (c.x > x); c.put(back, rp[2], 0.5 * (1 - a / 7.0))
        if a == 0:
            star4(c, g, x, y - 4, 12, core=K['white'], col=rp[4], edge=rp[3], light=lt, gain=1.6)
        sparks(c, g, f, b, x + 4, y - 6, 5151 + i, 9, (1.0, 2.6), 5, (rp[4], rp[3], rp[1]), lt, gravity=0.06, spread=(-1.2, 1.2))
    arrive = 4
    for j, (sx, sy) in enumerate(DB_FOES):
        ages = [f - (b + arrive + (1 if j == 1 else 0)) for b, _ in DB_WAVES]
        past = [a for a in ages if 0 <= a <= 4]
        foe_sigil(c, g, sx, sy, t + j * 0.3, r=6.5, hit=min(past) if past else -99)
        for i, (b, k) in enumerate(DB_WAVES):
            a = ages[i]
            rp, lt = ELEM[k]
            if 0 <= a <= 2:
                star4(c, g, sx - 2, sy, (6, 4, 2)[a], core=K['white'], col=rp[4], edge=rp[3], light=lt, gain=1.2)
            if 0 <= a <= 4 and i in (0, 2) or (0 <= a <= 1 and i in (1, 3)):       # Fuego and Tierra stay; Agua and Aire react
                elem_glyph(c, g, sx, sy - 10, k, s=1.0, gain=1.1, t=t)
            if i in (1, 3) and 0 <= a <= 4:
                reaction_burst(c, g, sx, sy - 9, a, DB_WAVES[i - 1][1], k, size=0.7)
    finish(c, g, t, 5157, BLUE[1], K['violet3'], LB)
    if burst == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Familiar de Ceniza
FA_EAT, FA_SPIT, FA_HIT = 4, 11, 15
FA_FOE = (70.0, 37.0)


def familiar_de_ceniza_frame(f):
    t = f / FRAMES
    c, g = blank()
    night_badlands(c, g, t, lava=0.7, moon=False)
    flap = math.sin(t * 3 * 2 * math.pi)                              # three wing beats per loop
    x, y = 28.0, 29.0 - flap * 1.4
    lit = 0.0 if f < FA_EAT else 1.0 if f <= FA_SPIT else max(0.0, 1 - (f - FA_SPIT) / 6.0)
    ash = (hexc('#1c1a20'), hexc('#35323c'), hexc('#5b5764'), hexc('#8d8896'))
    lean = 1.5 if f in (FA_SPIT, FA_SPIT + 1) else -1.0 if f in (FA_SPIT - 2, FA_SPIT - 1) else 0.0
    parts = []
    for side, tone in ((-1, 0), (1, 1)):                              # wings: three long feathers each, the far one darker
        bx, by = x + side * 2 - (2 if side > 0 else 0), y - 2
        w = np.zeros((AH, AW), bool)
        for j in range(4):
            a = -math.pi / 2 + side * (0.95 + 0.34 * j) + side * flap * 0.42
            ln = 22 - j * 2.6
            tipx, tipy = bx + math.cos(a) * ln, by + math.sin(a) * ln * (0.95 - 0.1 * flap)
            nx, ny = -math.sin(a) * 2.6, math.cos(a) * 2.6
            w |= c.poly([(bx - nx, by - ny), (lerp(bx, tipx, 0.7) - nx * 0.9, lerp(by, tipy, 0.7) - ny * 0.9), (tipx, tipy), (lerp(bx, tipx, 0.7) + nx * 0.9, lerp(by, tipy, 0.7) + ny * 0.9), (bx + nx, by + ny)])
        parts.append((w, tone))
    tail = c.poly([(x - 3, y + 6), (x - 9 - flap, y + 17), (x - 4, y + 14), (x - 1 - flap, y + 20), (x + 1, y + 13), (x + 4, y + 16), (x + 3, y + 5)])
    body = ((c.x - x) / 5.4) ** 2 + ((c.y - y - 2) / 7.5) ** 2 <= 1
    head = c.disc(x + 4 + lean, y - 7, 4.2)
    beak_open = f in (FA_EAT - 1, FA_EAT, FA_SPIT, FA_SPIT + 1)
    beak = c.poly([(x + 7 + lean, y - 9), (x + 13 + lean, y - (8 if beak_open else 6)), (x + 7 + lean, y - 6)]) | (c.poly([(x + 7 + lean, y - 5), (x + 11 + lean, y - 3), (x + 6 + lean, y - 3)]) if beak_open else c.pixel(-1, -1))
    whole = parts[0][0] | parts[1][0] | tail | body | head | beak
    c.put(dilate(whole) & ~whole, K['ink'])
    c.put(parts[0][0], ash[1]); c.put(tail, ash[1]); c.put(parts[1][0], ash[2])
    c.put(body, ash[2]); c.put(body & (c.x < x - 1), ash[3]); c.put(head, ash[2]); c.put(head & (c.y < y - 8), ash[3]); c.put(beak, ash[0])
    ember = 0.35 + 0.65 * lit
    seams = np.zeros((AH, AW), bool)                                  # the fire inside shows through the cracks
    for w, _ in parts:
        seams |= w & (((np.floor(c.x * 0.9 + c.y * 1.4)) % 6) == 0) & erode(w)
    seams |= body & ((np.abs(c.x - x + np.sin(c.y * 1.1) * 1.6) < 0.7) | (np.abs(c.y - y - 3 + np.sin(c.x) * 0.8) < 0.6)); seams |= tail & (((np.floor(c.x + c.y)) % 5) == 0) & erode(tail)
    c.put(seams, KG['fire2'] if lit < 0.4 else KG['fire4'], 0.55 + 0.45 * lit); g.add(seams, LG['fire'], 1.1 * ember)
    edge = whole & ~erode(whole) & (c.y > y + 4) ; c.put(edge, KG['fire2'], 0.4 + 0.6 * lit); g.add(edge, LG['fire'], 0.6 * ember)
    ey = c.rect(int(x + 5 + lean), int(y - 8), int(x + 6 + lean), int(y - 8)); c.put(ey, KG['fire5']); g.add(dilate(ey), LG['fire'], 1.3)
    for i in range(7):                                                # it sheds ash
        u = (t * 2 + i * 0.37) % 1.0
        m = c.pixel(x - 8 + (i * 5) % 17 + math.sin(u * 6 + i) * 2, y + 6 + u * 24); c.put(m, ash[3] if i % 2 else KG['fire2'], 1 - u)
    mx, my = x + 13, y - 6
    if f <= FA_EAT:                                                   # the element he used last flies into its beak
        u = ease_in_out((f + 1) / (FA_EAT + 1.0))
        px, py = lerp(4, mx, u), lerp(58, my, u) - math.sin(u * math.pi) * -6
        elem_glyph(c, g, px, py, 'fire', s=1.7 - 0.7 * u, gain=1.4, t=t)
    flash_star(c, g, f, FA_EAT + 1, mx - 3, my, 7, (KG['fire5'], KG['fire3']), LG['fire'])
    sx, sy = FA_FOE
    hit = f - FA_HIT
    foe_sigil(c, g, sx, sy, t, r=8.0, hit=hit if 0 <= hit <= 7 else -99)
    if FA_SPIT <= f < FA_HIT:
        u = (f - FA_SPIT + 1) / (FA_HIT - FA_SPIT)
        for j in range(5, 0, -1):
            v = max(0.0, u - 0.07 * j)
            m = c.disc(lerp(mx + 2, sx - 4, v), lerp(my, sy - 2, v) - math.sin(v * math.pi) * 5, 2.6 - j * 0.4); c.put(m, KG['fire2'], 0.8 - j * 0.12); g.add(m, LG['fire'], 0.5)
        elem_glyph(c, g, lerp(mx + 2, sx - 4, u), lerp(my, sy - 2, u) - math.sin(u * math.pi) * 5, 'fire', s=1.6, gain=1.4, t=t)
    if 0 <= hit <= 8:
        elem_pips(c, g, sx, sy - 13, 'fire', 1, t, age=hit, s=1.4, a=1.0 if hit < 7 else 0.6)
    flash_star(c, g, f, FA_HIT, sx - 3, sy - 1, 10, (KG['fire5'], KG['fire3']), LG['fire'], 1.5)
    sparks(c, g, f, FA_HIT, sx - 3, sy - 1, 5161, 12, (0.9, 2.3), 6, (KG['fire5'], KG['fire3'], KG['fire1']), LG['fire'], gravity=0.12)
    finish(c, g, t, 5163, KG['fire3'], K['violet3'], LG['ember'], n=7, gain=0.45)
    return c, g


# ---------------------------------------------------------------------------------------- Intercambio Astral
IA_GO, IA_SWAP = 3, 12


def intercambio_astral_frame(f):
    t = f / FRAMES
    c, g = blank()
    arcane_chamber(c, g, t)
    hx, hy, sx, sy = 17.0, 32.0, 71.0, 27.0
    low, high = 0.2, 0.95
    if f < IA_SWAP:
        k = 0.0
    elif f < 20:
        k = ease_out(min(1.0, (f - IA_SWAP + 1) / 3.0))
    else:
        k = 1 - ease_in_out((f - 19) / 5.0)
    # the eight of stars between them
    for i in range(44):
        a = i / 44.0 * 2 * math.pi
        x, y = 44 + math.cos(a) * 24, 30 + math.sin(2 * a) * 12
        tw = 0.5 + 0.5 * math.sin(i * 2.1 + t * 4 * math.pi)
        m = c.pixel(x, y); c.put(m, K['violet3'] if tw > 0.5 else K['violet1']); g.add(m, L['violet'], 0.3 + 0.7 * tw)
    power_ring(c, g, 44, 56, 30, 4.5, t, 0.8)
    pulse = max(0.0, math.sin(t * 4 * math.pi))
    life_heart(c, g, hx, hy, s=1.6, fill=lerp(low, high, k), beat=0.6 * pulse, flash=0.8 if f == IA_SWAP else 0.0)
    foe_sigil(c, g, sx, sy, t, r=9.0, hit=f - IA_SWAP if 0 <= f - IA_SWAP <= 6 else -99)
    hp_bar(c, g, sx, sy + 16, 20, lerp(high, low, k), flash=1.0 if f == IA_SWAP else 0.0)
    hp_bar(c, g, hx, hy + 17, 20, lerp(low, high, k), flash=1.0 if f == IA_SWAP else 0.0)
    if IA_GO <= f < IA_SWAP:                                          # the full one and the empty one change places
        u = ease_in_out((f - IA_GO + 1) / (IA_SWAP - IA_GO))
        for who, (a0, a1) in enumerate(((0.0, math.pi), (math.pi, 2 * math.pi))):
            for j in range(9, -1, -1):
                v = max(0.0, u - j * 0.03)
                a = lerp(a0, a1, v)
                x, y = 44 + math.cos(a) * 27, 30 - math.sin(a) * 13
                r = (4.6 if who == 0 else 3.6) * (1 - j / 10.0)
                m = c.disc(x, y, r)
                if who == 0:
                    c.put(m, KW['crim3'] if j > 4 else KW['crim4']); g.add(m, LW['crimson'], 0.3)
                else:
                    c.put(m, K['violet0'] if j > 4 else K['vio1']); rim = dilate(m) & ~m; c.put(rim, K['violet3'], 0.7); g.add(rim, L['violet'], 0.3)
                if j == 0:
                    c.put(c.disc(x - 0.6, y - 0.6, r * 0.5), K['white'] if who == 0 else K['ink'])
    for x, y, cols, lt in ((hx, hy, (KW['crim5'], KW['crim4']), LW['crimson']), (sx, sy, (K['violet4'], K['violet3']), L['violet'])):
        flash_star(c, g, f, IA_SWAP, x, y, 13, cols, lt, 1.5)
    sparks(c, g, f, IA_SWAP, hx, hy, 5171, 12, (0.8, 2.2), 6, CRIM, LW['crimson'], gravity=0.02)
    sparks(c, g, f, IA_SWAP, sx, sy, 5173, 12, (0.8, 2.2), 6, VIO, L['violet'], gravity=0.1)
    heal_crosses(c, g, f, IA_SWAP + 1, hx, hy - 10, count=3, life=7, spread=9, seed=5175)
    finish(c, g, t, 5177, K['violet3'], KW['crim4'], L['violet'])
    return c, g


# ---------------------------------------------------------------------------------------- Volver Atrás
def volver_atras_frame(f):
    t = f / FRAMES
    c, g = blank()
    clock_tower(c, g, t)
    x, y, R = 44.0, 31.0, 26.0
    d = np.hypot(c.x - x, c.y - y)
    face = d <= R
    c.put((d <= R + 2.2) & (d > R + 1), K['ink'])
    c.put(face, K['teal1'], 0.85); c.put(face & (d <= R - 7), K['night1'], 0.7)
    rim = (d <= R + 1) & (d > R - 1.2)
    c.put(rim, KG['gold1']); c.put(rim & (c.x + c.y < x + y - 6), KG['gold3']); c.put(rim & (c.x + c.y > x + y + 12), KG['gold0'] if 'gold0' in KG else KG['wood1'])
    g.add(rim, LG['gold'], 0.18)
    for i in range(12):
        a = i * math.pi / 6
        m = c.line(x + math.cos(a) * (R - 5), y + math.sin(a) * (R - 5), x + math.cos(a) * (R - (2 if i % 3 else 1)), y + math.sin(a) * (R - (2 if i % 3 else 1)))
        if i % 3 == 0:
            m = dilate(m) & (d < R - 1.2) & (d > R - 6)
        c.put(m, K['cyan3'] if i % 3 == 0 else K['cyan1']); g.add(m, L['cyan'], 0.7 if i % 3 == 0 else 0.3)
    swift = f + math.sin(t * 2 * math.pi + math.pi) * 2.2             # backwards, faster in the middle of the loop
    a_min = -math.pi / 2 - swift / FRAMES * 2 * math.pi * 2
    a_hour = -math.pi / 2 - 0.9 - swift / FRAMES * 2 * math.pi
    for a, r0, ln, w, col in ((a_min, 0, R - 5, 0, K['cyan3']), (a_hour, 0, R - 11, 1, K['cyan4'])):      # the light they leave behind
        ang = np.arctan2(c.y - y, c.x - x)
        behind = (ang - a) % (2 * math.pi)
        wake = (d < ln) & (d > 8) & (behind < 0.9)
        c.put(wake, K['cyan1'], 0.55 * (1 - behind / 0.9)); g.add(wake, L['cyan'], 0.28 * (1 - behind / 0.9))
        hand = c.line(x + math.cos(a) * 9, y + math.sin(a) * 9, x + math.cos(a) * ln, y + math.sin(a) * ln)
        hand = dilate(hand) if w else hand | shift(hand, 1, 0)
        c.put(dilate(hand) & ~hand & face, K['ink']); c.put(hand, col); g.add(hand, L['cyan'], 0.9)
    if f < 3:
        fill = 0.3
    elif f <= 14:
        fill = lerp(0.3, 1.0, (f - 2) / 12.0)
    elif f <= 19:
        fill = 1.0
    else:
        fill = lerp(1.0, 0.3, ease_in_out((f - 19) / 5.0))
    near = min([abs(f - b) for b in (6, 9, 12)])
    life_heart(c, g, x, y, s=1.5, fill=fill, flash=0.5 if f == 14 else 0.0, beat=1.0 if near == 0 else 0.0)
    for i, (b, ox) in enumerate(((1, -7.0), (4, 6.0), (7, -1.0))):    # what it lost climbs back
        a = f - b
        if 0 <= a <= 5:
            u = (a / 5.0) ** 1.4
            px, py = lerp(x + ox * 2.4, x + ox * 0.3, u), lerp(63, y + 5, u)
            for j in range(1, 5):
                m = c.pixel(px, py + 2 + j * 2); c.put(m, KW['crim4'] if j < 3 else K['cyan2'], 1 - j * 0.18); g.add(m, L['cyan'], 0.4)
            blood_drop(c, g, px, py, s=1.35)
        if a == 5:
            star4(c, g, x + ox * 0.3, y + 5, 5, core=K['white'], col=KW['crim5'], edge=KW['crim4'], light=LW['crimson'])
    flash_star(c, g, f, 14, x, y, 15, (K['cyan4'], K['cyan3']), L['cyan'], 1.5)
    heal_crosses(c, g, f, 14, x, y - 9, count=3, life=7, spread=11, seed=5181)
    finish(c, g, t, 5183, K['cyan3'], KG['gold3'], L['cyan'])
    return c, g


# ---------------------------------------------------------------------------------------- Libro de Monstruos
LM_INK, LM_READ, LM_RISE = 2, 11, 13
LM_BOOK, LM_FOE = (31.0, 44.0), (70.0, 16.0)


def great_book(c, g, x, y, t, glow, flutter):
    """A bestiary open on a lectern: thick pages that curve from the spine, lines of writing on the left, a blank plate on the
    right for whatever it learns."""
    post = c.poly([(x - 3, 62), (x - 2, y + 7), (x + 2, y + 7), (x + 3, 62)]) | c.rect(int(x) - 9, 60, int(x) + 9, 62)
    desk = c.poly([(x - 20, y + 5), (x + 20, y + 5), (x + 15, y + 9), (x - 15, y + 9)])
    for m, col in ((post, KG['wood1'] if 'wood1' in KG else K['brown1']), (desk, KG['wood2'] if 'wood2' in KG else K['brown2'])):
        c.put(outline_mask(m), K['ink']); c.put(m, col)
    c.put(desk & (c.y < y + 6), KG['gold1'])
    dx = c.x - x
    curve = 3.4 * np.sin(np.clip(np.abs(dx) / 21.0, 0, 1) * math.pi * 0.62) ** 0.8                 # each page swells away from the spine
    top, bot = y - 11 - curve * 0.8 + 2.4, y + 4 - curve * 0.8 + 2.0
    inside = np.abs(dx) <= 21
    page = inside & (c.y >= top) & (c.y <= bot)
    cover = (np.abs(dx) <= 22.5) & (c.y >= top + 1) & (c.y <= bot + 2)
    c.put(dilate(cover | page) & ~(cover | page), K['ink'])
    c.put(cover, K['violet1']); c.put(cover & (np.abs(dx) > 21), KG['gold2'])
    paper, shade, dark = hexc('#efe2c4'), hexc('#cdb996'), hexc('#9c8562')
    c.put(page, paper); c.put(page & (dx > 0) & (dx < 5), shade); c.put(page & (dx < 0) & (dx > -3), shade); c.put(page & (np.abs(dx) > 18.5), shade)
    c.put(page & (c.y > bot - 1.2), dark); c.put(page & (np.abs(dx) <= 0.6), K['ink'])
    for i in range(5):                                                # writing
        ln = page & (np.abs(c.y - (top + 3 + i * 2.2)) <= 0.55) & (dx < -4) & (dx > -18 + (i * 5) % 7) & ((np.floor(c.x * 0.8 + i * 3) % 4) != 0)
        c.put(ln, K['violet2'] if i % 2 else K['violet1']); g.add(ln, L['violet'], 0.15 + 0.6 * glow)
    plate = page & (dx >= 5) & (dx <= 17) & (c.y >= top + 2) & (c.y <= bot - 2.4); c.put(plate & ~erode(plate), dark, 0.8)
    if flutter > 0:                                                   # a leaf turns
        tip = x + 20 - flutter * 34
        leaf = c.poly([(x, y + 3), (x, y - 9), (tip, y - 13 - flutter * 9), (tip + 2, y - 1 - flutter * 9)])
        c.put(outline_mask(leaf), K['ink']); c.put(leaf, paper); c.put(leaf & (c.y > y - 5 - flutter * 5), shade)
    g.add(page, L['violet'], 0.10 * glow)


def libro_de_monstruos_frame(f):
    t = f / FRAMES
    c, g = blank()
    wizard_tower(c, g, t, window=(12, 14))
    bx, by = LM_BOOK
    sx, sy = LM_FOE
    reading = LM_INK <= f <= LM_READ
    foe_sigil(c, g, sx, sy, t, r=9.0, a=0.5 if reading and f % 2 else 0.9)
    gl = type_glyph(c, sx, sy + 15, 'attack') | type_glyph(c, sx + 1, sy + 15, 'attack')          # what it was about to do
    k = 1.0 if f < LM_INK else max(0.0, 1 - (f - LM_INK) / 7.0) if f <= LM_READ else 0.0 if f < 20 else (f - 19) / 4.0
    if k > 0:
        c.put(dilate(gl) & ~gl, K['ink'], k); c.put(gl, KW['crim5'], k); g.add(gl, LW['crimson'], k)
    flut = (0.4, 0.9, 0.5)[f - LM_READ + 1] if LM_READ - 1 <= f <= LM_READ + 1 else 0.0
    great_book(c, g, bx, by, t, 1.0 if reading or f <= LM_RISE + 3 else 0.35, flut)
    if reading:                                                       # the ink runs down into the page
        for j in range(16):
            u = ((f - LM_INK) / 6.0 + j / 16.0) - 0.35
            if not 0 <= u <= 1:
                continue
            px = lerp(sx - 3, bx + 11, u) + math.sin(u * 9 + j) * 2.2 * (1 - u); py = lerp(sy + 8, by - 4, u) - math.sin(u * math.pi) * 7
            m = c.disc(px, py, 1.7 - 0.8 * u); c.put(m, KW['crim2'] if j % 3 else KW['crim4']); g.add(m, LW['crimson'], 0.6)
    drawn = min(1.0, max(0.0, (f - 5) / 6.0)) if f < 19 else (23 - f) / 5.0
    if drawn > 0:                                                     # and draws the monster on it
        px, py = bx + 11, by - 4
        ring = ellipse_ring(c, px, py, 5.0, 3.0, 0.7) & (((np.arctan2(c.y - py, c.x - px) / (2 * math.pi)) % 1) < drawn)
        dot = c.disc(px, py, 1.2)
        c.put(ring | dot, KW['crim3'], drawn); g.add(ring | dot, LW['crimson'], 0.8 * drawn)
    flash_star(c, g, f, LM_READ, bx + 11, by - 4, 10, (KW['crim5'], KW['crim4']), LW['crimson'])
    if LM_RISE <= f <= 22:                                            # the move, now a card of his
        a = f - LM_RISE
        u = ease_out(min(1.0, (a + 1) / 5.0)); k = 1.0 if a <= 6 else 1 - (a - 6) / 4.0
        cx, cy = bx + 1, lerp(by - 6, 15, u) + math.sin(t * 4 * math.pi) * 0.5
        glow = c.disc(cx, cy, 15); g.add(glow, L['violet'], 0.22 * k)
        type_card(c, g, cx, cy, 'attack', wscale=math.cos(min(1.0, a / 4.0) * 2 * math.pi) if a < 4 else 1.0, alpha=k, glow=0.8, size=1.75)
        if a in (4, 5):
            star4(c, g, cx + 7, cy - 10, 6 - (a - 4) * 3, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
    sparks(c, g, f, LM_RISE, bx + 2, by - 6, 5191, 12, (0.8, 2.0), 6, VIO, L['violet'], gravity=-0.04, spread=(0.3, math.pi - 0.3))
    finish(c, g, t, 5193, K['violet3'], KW['crim4'], L['violet'])
    return c, g


ILLUSTRATIONS = {
    'cometa_lejano': cometa_lejano_frame, 'runa_trampa': runa_trampa_frame, 'envolverse_en_llamas': envolverse_en_llamas_frame,
    'cadena_arcana': cadena_arcana_frame, 'bolsillo_dimensional': bolsillo_dimensional_frame, 'desbordar': desbordar_frame,
    'familiar_de_ceniza': familiar_de_ceniza_frame, 'intercambio_astral': intercambio_astral_frame, 'volver_atras': volver_atras_frame,
    'libro_de_monstruos': libro_de_monstruos_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
