"""Animated pixel-art illustrations for the mage's loot cards, second batch: the 9 uncommons (88x64, 24 frames at 12
fps, seamless loop). Same vocabulary as mage_pool_art.py (element glyphs over the sigils, reactions in pink, the void
ring of Vacío round her mana crystals) and docs/art-style.md.
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, frac, vignette, star4, motes, outline_mask
from mage_art import sparks, ellipse_ring, flame, paint_flame
from warrior_art import shake, dust_puffs, falling_sparks
from rogue_pool_art import mana_drop, speed_lines, converge
from rogue_pool_art_3 import plus_marks, rising_card
from rogue_pool_art_4 import hourglass, comet
from rogue_pool_art_5 import power_ring
from warrior_pool_art import foe_sigil, contact_shadow
from mage_pool_art import (KG, LG, PINK, FIRE_SPARKS, AQUA_SPARKS, CLAY_SPARKS, AIR_SPARKS, lerp, ward_rings,
                           tear_mask, stone_mask, swirl_mask, elem_glyph, elem_pips, elem_orb, reaction_burst,
                           reaction_sparks, mana_row, spend, smoke, fire_burst, fire_ball, wizard_tower, night_badlands,
                           sea_cliff, windy_heath, arcane_hall, rock)


# ---------------------------------------------------------------------------------------- Burbuja
BU_C = (34.0, 30.0)
BU_MANA = (14.0, 57.0)
BU_GLASS = (72.0, 34.0)


def bubble(c, g, x, y, r, t, wob=0.0, a=1.0):
    """A soap bubble: a thin rim that shimmers through her element colours, a highlight at the upper left."""
    if r < 1:
        return
    ang = np.arctan2(c.y - y, c.x - x)
    rr = r * (1 + wob * np.sin(ang * 3 + t * 8 * math.pi))
    d = np.hypot(c.x - x, c.y - y)
    rim = np.abs(d - rr) <= 0.6
    hue = (ang / (2 * math.pi) + t * 2) % 1
    c.put(rim & (hue < 0.33), KG['aqua3'], a)
    c.put(rim & (hue >= 0.33) & (hue < 0.66), KG['pink3'], a)
    c.put(rim & (hue >= 0.66), KG['air3'], a)
    c.put((d < rr - 0.6) & (d > rr - 2.2), KG['aqua1'], 0.22 * a)
    hl = (np.abs(d - rr * 0.72) <= 0.6) & (ang > -2.6) & (ang < -1.7)
    c.put(hl, K['white'], a)
    g.add(rim, LG['aqua'], 0.45 * a)
    g.add(hl, L['white'], 0.5 * a)


def burbuja_frame(f):
    """8 block; Vacío: her block lasts one more turn. She spends her last crystal (the void wakes), a bubble swells round
    her ward, the hourglass turns (the turn ends) and the ward stays sealed inside; then the bubble pops."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    sea_cliff(c, g, t, moon=(58, 12))
    bx, by = BU_C
    paid = 1
    void = 0.0 if f < paid else min(1.0, (f - paid + 1) / 3.0) * (1.0 if f < 21 else 0.4)
    mana_row(c, g, BU_MANA[0], BU_MANA[1], 1 if f < paid else 0, total=1, void=void, t=t)
    spend(c, g, f, paid, *BU_MANA, seed=901)
    # the hourglass on the rock: turns over on frames 10-13 (end of turn), its cold wave rolls past
    hx, hy = BU_GLASS
    th = 0.0 if f < 10 else math.pi * min(1.0, (f - 9) / 4.0)
    sand = 0.15 if f < 10 else 0.85 if f < 14 else 0.85 - (f - 14) * 0.07
    hourglass(c, g, hx, hy, th, sand, 14 <= f <= 22)
    if 13 <= f <= 17:
        rad = (f - 12) * 10
        wave = (np.abs(np.hypot(c.x - hx, c.y - hy) - rad) <= 0.8) & (c.x < hx)
        c.put(wave, K['steel3'], 0.6)
        g.add(wave, L['blue'], 0.3)
    # the ward (it would fade at the turn's end; the bubble holds it)
    if 4 <= f <= 20:
        ward_rings(c, g, bx, by, min(f - 4, 3), size=11, life=8)
    r = {2: 3, 3: 7, 4: 11, 5: 14, 6: 15.5, 7: 15}.get(f, 15.0 if 8 <= f <= 19 else 0.0)
    wob = 0.08 if f in (5, 6, 14, 15) else 0.03
    if f == 14:
        r = 14.0
    bubble(c, g, bx, by, r, t, wob=wob)
    if f == 8 or f == 16:
        star4(c, g, bx - 8, by - 9, 3, core=K['white'], col=KG['aqua4'], edge=KG['aqua3'], light=LG['aqua'])
    if f == 20:                                                    # it pops
        for i in range(10):
            ang = i / 10 * 2 * math.pi
            m = c.pixel(bx + math.cos(ang) * 16, by + math.sin(ang) * 16)
            c.put(m, KG['aqua4'])
            g.add(m, LG['aqua'], 0.8)
        star4(c, g, bx, by, 6, core=K['white'], col=KG['aqua4'], edge=KG['aqua3'], light=LG['aqua'])
    sparks(c, g, f, 20, bx, by, 903, 12, (1.0, 2.2), 4, AQUA_SPARKS, LG['aqua'], gravity=0.1)
    for i in range(5):                                             # small bubbles drifting up from the sea
        u = frac(t * (1 + i % 2) + i * 0.21)
        x = 8 + i * 15 + math.sin(u * 6 + i) * 2
        y = 52 - u * 34
        if 0.1 < u < 0.9:
            ring = np.abs(np.hypot(c.x - x, c.y - y) - 1.3) <= 0.5
            c.put(ring, KG['aqua3'], 0.7)
            g.add(ring, LG['aqua'], 0.2)
    motes(c, g, t, 905, 6, (4, 8, 84, 48), KG['aqua3'], KG['pink3'], LG['aqua'], gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Ciclón
CI_SIGILS = ((44.0, 18.0), (62.0, 30.0), (78.0, 20.0))


def tornado(c, g, wx, base, a, t, size=1.0):
    """A whirlwind in her air colours: narrow at the ground, wide at the top, bands spiralling round it."""
    H = 40.0 * size * a
    if H < 2:
        return np.zeros((AH, AW), bool)
    k = np.clip((base - c.y) / H, 0, 1)
    sway = np.sin(k * math.pi * 1.3 + t * math.pi * 6) * 2.5 * k
    half = (1.5 + 11.0 * k ** 1.4) * size
    X = (c.x - wx - sway) / np.maximum(half, 0.5)
    m = (c.y <= base) & (c.y >= base - H) & (np.abs(X) <= 1)
    ph = np.arcsin(np.clip(X, -1, 1)) / math.pi
    band = ((ph + (base - c.y) * 0.15 - t * 8) % 1)
    c.put(m, KG['air0'], 0.85)
    c.put(m & (band < 0.45), KG['air1'])
    c.put(m & (band < 0.22), KG['air2'])
    c.put(m & (band < 0.08) & (np.abs(X) < 0.85), KG['air4'])
    edge = m & ((np.abs(X) > 0.84) | ~shift(m, 0, 1))
    c.put(edge & (c.x < wx), KG['air3'])
    g.add(m & (band < 0.22), LG['air'], 0.35 * a)
    g.add(m & (band < 0.08), LG['air'], 0.5 * a)
    return m


def ciclon_frame(f):
    """4 damage and 2 Aire to all enemies: a whirlwind rises off the heath, sweeps through the three sigils one after
    another and leaves two swirls on each."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    windy_heath(c, g, t, tone=1)
    hits = (8, 11, 14)
    xs = {0: 14, 1: 15, 2: 16, 3: 18, 4: 21, 5: 25, 6: 30, 7: 36, 8: 42, 9: 48, 10: 54, 11: 60, 12: 66, 13: 71, 14: 76,
          15: 80, 16: 84, 17: 88}
    a = {0: 0.0, 1: 0.15, 2: 0.35, 3: 0.6, 4: 0.85}.get(f, 1.0 if f <= 16 else 0.0)
    if f >= 21:
        a = (f - 20) / 4.0 * 0.4                                    # a new one starts to spin up as the loop closes
    wx = xs.get(f, 14 + (f - 21) * 0.0)
    for i, (sx, sy) in enumerate(CI_SIGILS):
        ah = f - hits[i]
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=ah if 0 <= ah <= 4 else -99, r=5.0)
    m = tornado(c, g, wx, 50, a, t)
    if a > 0.3:
        dust_puffs(c, wx, 50, f, max(0, f - 2), 4, 1.6, rise=0.6, life=6, seed=911 + f % 3)
    for i, (sx, sy) in enumerate(CI_SIGILS):
        ah = f - hits[i]
        if ah == 0:
            star4(c, g, sx, sy, 6, core=K['white'], col=KG['air4'], edge=KG['air3'], light=LG['air'], gain=1.2)
        sparks(c, g, f, hits[i], sx, sy, 913 + i, 8, (0.8, 2.0), 6, AIR_SPARKS, LG['air'], gravity=0.0)
        if ah >= 1 and f <= 22:
            elem_pips(c, g, sx, sy - 9, 'air', 2, t, age=ah - 1, spacing=5, s=0.85)
    # debris whirling round the funnel
    if a > 0.3:
        for i in range(6):
            th = t * 2 * math.pi * 4 + i * 1.05
            h = 8 + i * 5
            x = wx + math.cos(th) * (4 + h * 0.3)
            y = 50 - h + math.sin(th) * 1.5
            lf = c.disc(x, y, 0.9) | c.pixel(x + 1, y)
            c.put(lf, KG['grass3'] if i % 2 else KG['clay2'], 0.9 if math.sin(th) > 0 else 0.5)
    motes(c, g, t, 915, 6, (4, 8, 84, 48), KG['air3'], KG['air2'], LG['air'], gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Concentración
CO_ORB = (44.0, 28.0)


def concentracion_frame(f):
    """A power that draws 2: on her rune circle a crystal orb gathers the light of the candles round it, the circle
    settles into the floor and two cards rise out of the orb's light."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    wizard_tower(c, g, t, window=(14, 18))
    ox, oy = CO_ORB
    focus = {3: 0.3, 4: 0.6, 5: 0.9, 6: 1.0, 7: 1.0, 8: 1.0, 9: 0.9, 10: 0.7}.get(f, 0.35)
    power_ring(c, g, ox, 52, 22, 3.6, t, 0.5 + 0.5 * min(1.0, focus * 1.2))
    for i, x in enumerate((24, 34, 54, 64)):                      # candles on the circle bow towards the orb
        y = 50 - (i % 2)
        c.put(c.rect(x - 1, y - 3, x + 1, y), KP_LINEN)
        lean = (ox - x) * 0.06 * focus
        flame(c, g, x + lean * 0.3, y - 3, 3 + 1.2 * focus, 1.2, t, i * 0.4, sway_amp=0.5 + lean, side=False, flicks=False)
        if 3 <= f <= 9:
            u = frac((f - 3) / 4.0 + i * 0.25)
            m = c.pixel(lerp(x, ox, u), lerp(y - 6, oy, u) - math.sin(u * math.pi) * 4)
            c.put(m, KG['fire4'])
            g.add(m, LG['ember'], 0.8)
    # the orb on a little stand
    stand = c.poly([(ox - 4, 50), (ox - 2, 38), (ox + 2, 38), (ox + 4, 50)])
    c.put(outline_mask(stand), K['ink'])
    c.put(stand, KG['shelf2'])
    c.put(stand & (c.x < ox - 0.5), KG['book3'])
    d = np.hypot(c.x - ox, c.y - oy) / 8.0
    orb = d <= 1.0
    c.put(outline_mask(orb), K['ink'])
    c.put(orb, K['violet0'])
    c.put(orb & (d < 0.85), K['violet1'])
    swirl = orb & (np.abs(np.sin(np.arctan2(c.y - oy, c.x - ox) * 2 + d * 6 - t * 8 * math.pi)) < 0.35)
    c.put(swirl, K['violet2'])
    c.put(orb & (d < 0.35 + 0.25 * focus), K['violet3'])
    c.put(orb & (d < 0.15 + 0.15 * focus), K['white'])
    c.put(orb & (np.abs(d - 0.7) < 0.12) & (c.x < ox - 2) & (c.y < oy - 2), K['white'])
    g.add(c.disc(ox, oy, 10), L['violet'], 0.25 + 0.5 * focus)
    g.add(orb & (d < 0.5), L['white'], 0.3 * focus)
    for k in range(3):                                            # rings of thought closing on it
        r = 22 - ((f * 2 + k * 6) % 18)
        if 9 <= r <= 22 and f <= 11:
            ring = np.abs(np.hypot(c.x - ox, (c.y - oy) * 1.2) - r) <= 0.5
            c.put(ring, K['violet3'], 0.6 * (22 - r) / 13)
            g.add(ring, L['violet'], 0.3 * (22 - r) / 13)
    if f == 8:
        star4(c, g, ox, oy, 7, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
    rising_card(c, g, f, 10, ox - 12, oy + 4, oy - 12, life=8, seed=21)
    rising_card(c, g, f, 12, ox + 12, oy + 4, oy - 12, life=8, seed=22)
    motes(c, g, t, 921, 7, (4, 8, 84, 48), K['violet3'], KG['fire4'], L['violet'], gain=0.4)
    vignette(c, 0.72)
    return c, g


KP_LINEN = hexc('#d8cbb2')


# ---------------------------------------------------------------------------------------- Hechizo Menor
HM_BOOK = (22.0, 42.0)
HM_SIGIL = (68.0, 26.0)


def grimoire(c, g, x, y, t, glow=0.0, flutter=0.0):
    """An open grimoire on a lectern: two pages with lines of runes, a page lifting with `flutter`."""
    lec = c.poly([(x - 3, 52), (x - 1, y + 3), (x + 1, y + 3), (x + 3, 52)]) | c.rect(int(x) - 5, 51, int(x) + 5, 52)
    c.put(outline_mask(lec), K['ink'])
    c.put(lec, KG['shelf2'])
    left = c.poly([(x - 11, y - 1), (x, y + 2), (x, y - 4), (x - 11, y - 6)])
    right = c.poly([(x + 11, y - 1), (x, y + 2), (x, y - 4), (x + 11, y - 6)])
    cover = c.poly([(x - 12, y), (x, y + 3), (x + 12, y), (x + 12, y - 1), (x, y + 2), (x - 12, y - 1)])
    c.put(outline_mask(left | right | cover), K['ink'])
    c.put(cover, KG['book0'])
    c.put(left | right, KP_LINEN)
    c.put(left & (c.x < x - 6), hexc('#b8a888'))
    for i in range(3):
        for side in (-1, 1):
            yy = y - 4 + i * 1.6 + abs(c.x - x).mean() * 0 
            ln = (np.abs(c.y - (y - 4.2 + i * 1.8 + np.abs(c.x - x) * 0.1)) <= 0.4) & (side * (c.x - x) > 1.5) & (side * (c.x - x) < 9.5)
            ln &= ((np.floor(c.x * 1.7) % 3) != 0)
            c.put(ln, K['violet2'])
            g.add(ln, L['violet'], 0.2 + 0.6 * glow)
    if flutter > 0:
        tip = x + 10 - flutter * 16
        pg = c.poly([(x, y + 2), (x, y - 4), (tip, y - 6 - flutter * 6), (tip + 1, y - 1 - flutter * 5)])
        c.put(outline_mask(pg), K['ink'])
        c.put(pg, KP_LINEN)
    g.add(left | right, L['violet'], 0.1 * glow)


def glyph_rune(c, g, x, y, spin, s=1.0, gain=1.0):
    """A spell glyph: a small violet diamond with a cross inside and four ticks, turning."""
    co, si = math.cos(spin), math.sin(spin)
    dx, dy = c.x - x, c.y - y
    lx, ly = dx * co + dy * si, -dx * si + dy * co
    d = np.abs(lx) + np.abs(ly)
    m = (np.abs(d - 4 * s) <= 0.6) | ((np.abs(lx) <= 0.5) & (np.abs(ly) <= 2.6 * s)) | ((np.abs(ly) <= 0.5) & (np.abs(lx) <= 2.6 * s))
    m |= (np.abs(d - 6 * s) <= 0.5) & ((np.abs(lx) < 0.8) | (np.abs(ly) < 0.8))
    c.put(dilate(m) & ~m, K['violet0'])
    c.put(m, K['violet3'])
    c.put(m & (d < 1.2), K['white'])
    g.add(m, L['violet'], 0.8 * gain)


def hechizo_menor_frame(f):
    """6 damage: a glyph lifts off the page of her grimoire, turns over the book, flies at the sigil and bursts."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    wizard_tower(c, g, t, window=(46, 18))
    bx, by = HM_BOOK
    sx, sy = HM_SIGIL
    hit = 11
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    glow = {2: 0.4, 3: 0.8, 4: 1.0, 5: 1.0, 6: 0.8, 7: 0.5}.get(f, 0.15)
    flutter = {14: 0.3, 15: 0.7, 16: 1.0, 17: 0.6}.get(f, 0.0)
    grimoire(c, g, bx, by, t, glow, flutter)
    if 2 <= f <= 8:
        k = ease_out((f - 1) / 7.0)
        glyph_rune(c, g, bx + 1, lerp(by - 5, by - 18, k), t * 6 * math.pi, s=0.5 + 0.5 * k)
        converge(c, g, f, bx + 1, by - 18, 4, 4, 931, 7, 10, (K['violet4'], K['violet2']), L['violet'])
    elif 9 <= f <= 10:
        u = {9: 0.4, 10: 0.8}[f]
        x, y = lerp(bx + 1, sx, u), lerp(by - 18, sy, u) - math.sin(u * math.pi) * 6
        pu = u - 0.25
        comet(c, g, x, y, lerp(bx + 1, sx, pu), lerp(by - 18, sy, pu) - math.sin(pu * math.pi) * 6,
              (K['violet1'], K['violet2'], K['violet4']), L['violet'], r=2.0)
        glyph_rune(c, g, x, y, f * 1.3, s=1.0, gain=1.3)
    if 0 <= age <= 3:
        star4(c, g, sx, sy, {0: 10, 1: 7, 2: 4, 3: 2}[age], core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.4)
        ring = np.abs(np.hypot(c.x - sx, c.y - sy) - (4 + age * 4)) <= 0.6
        c.put(ring, K['violet3'], 1 - age / 4)
        g.add(ring, L['violet'], 0.7 * (1 - age / 4))
    sparks(c, g, f, hit, sx, sy, 933, 12, (1.0, 2.6), 7, (K['violet4'], K['violet3'], K['violet1']), L['violet'], gravity=0.12)
    if hit <= f <= hit + 3:
        plus_marks(c, g, sx + 8, sy - 2, f - hit, count=2, col=K['violet4'], light=L['violet'])
    motes(c, g, t, 935, 7, (4, 8, 84, 48), K['violet3'], K['cyan3'], L['violet'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Llamarada
LL_SIGIL = (60.0, 30.0)


def fire_pillar(c, g, x, base, h, w, t, gain=1.0):
    """A pillar of flame bursting up out of the ground."""
    if h < 1:
        return
    u = np.clip((base - c.y) / h, 0, 1)
    wig = 1 + 0.18 * np.sin((u * 3 - t * 8) * math.pi * 2)
    hw = w * (1 - u * 0.55) * wig
    dx = np.abs(c.x - x - np.sin(u * math.pi * 2 + t * 6 * math.pi) * u * 1.5)
    on = (c.y <= base) & (c.y >= base - h)
    d = dx / np.maximum(hw, 0.5)
    lab = np.zeros((c.h, c.w), int)
    lab[on & (d <= 1.0)] = 2
    lab[on & (d <= 0.7) & (u < 0.9)] = 3
    lab[on & (d <= 0.45) & (u < 0.7)] = 4
    lab[on & (d <= 0.22) & (u < 0.45)] = 5
    lab[(lab == 0) & dilate(lab > 0)] = 1
    paint_flame(c, g, lab, gain)


def llamarada_frame(f):
    """6 damage and 2 Fuego; Reacción: +6 damage. The enemy is soaked (two drops); the ground under it glows and a
    pillar of flame bursts up through it: fire meets water in steam and the blast doubles."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, lava=1.0, moon=False)
    sx, sy = LL_SIGIL
    burst, react = 8, 10
    foe_sigil(c, g, sx, sy, t, hit=(f - burst) if f >= burst else -99, r=6.5)
    if f < react or f >= 22:
        elem_pips(c, g, sx, sy - 12, 'water', 2, t, a=1.0 if f < react else 0.5)
    glow = {3: 0.3, 4: 0.5, 5: 0.7, 6: 0.9, 7: 1.0}.get(f, 0.0)
    if glow:                                                    # the ground under it cracks and glows
        crack = (np.abs(c.y - 51) <= 0.6) & (np.abs(c.x - sx) <= 4 + 6 * glow) & ((np.floor(c.x * 0.7) % 2) == 0)
        c.put(crack, KG['fire3'], glow)
        g.add(crack, LG['fire'], 0.7 * glow)
        sparks(c, g, f, f - 1, sx, 50, 941 + f, 3, (0.3, 0.8), 3, FIRE_SPARKS, LG['ember'], gravity=-0.05)
    h = {8: 20, 9: 36, 10: 44, 11: 46, 12: 44, 13: 38, 14: 28, 15: 16, 16: 6}.get(f, 0)
    fire_pillar(c, g, sx, 51, h, 7.0 if f >= react else 5.0, t, gain=1.3 if f >= react else 1.0)
    if f >= burst and f < react:
        elem_pips(c, g, sx + 8, sy - 12, 'fire', 2, t, age=f - burst)
    reaction_burst(c, g, sx, sy - 12, f - react + 1, 'water', 'fire', size=1.1)
    reaction_sparks(c, g, f, react, sx, sy - 12, 943)
    smoke(c, f, react, sx, sy - 14, 7, 9, seed=945, spread=6, rise=1.6, cols=(K['steel1'], K['steel3']))
    if react <= f <= react + 4:
        plus_marks(c, g, sx + 12, sy, f - react, count=2, col=KG['pink3'], light=LG['pink'])
        plus_marks(c, g, sx - 12, sy + 4, f - react, count=2, col=KG['fire4'], light=LG['fire'])
    sparks(c, g, f, burst, sx, sy, 947, 14, (1.2, 3.0), 8, FIRE_SPARKS, LG['ember'], gravity=0.16)
    motes(c, g, t, 949, 8, (4, 8, 84, 48), KG['fire4'], KG['pink3'], LG['ember'], gain=0.45)
    vignette(c, 0.72)
    if f == burst:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Muro de Maná
MM_MANA = (30.0, 56.0)
MM_WALL = (44.0, 34.0)


def mana_brick(c, g, x, y, w, h, k, gain=1.0):
    """A block of blue mana crystal: faceted, lit upper left, glowing."""
    m = (np.abs(c.x - x) <= w) & (np.abs(c.y - y) <= h) & ~((np.abs(c.x - x) > w - 1) & (np.abs(c.y - y) > h - 1))
    c.put(outline_mask(m), K['ink'])
    c.put(m, KG['mana1'])
    c.put(m & ((c.x - x) + (c.y - y) * 0.8 < 0), KG['mana2'])
    c.put(m & ((c.x - x) + (c.y - y) * 0.8 < -w * 0.9), KG['mana3'])
    c.put(m & (c.x - x > w - 1.5), KG['mana0'])
    g.add(m, LG['mana'], 0.5 * k * gain)
    return m


def muro_mana_frame(f):
    """5 block for each mana she has left: her three crystals rise one by one, grow into blocks of crystal and stack
    into a wall; the ward over it grows with each block."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=0.5)
    mx, my = MM_MANA
    left = 3 - sum(1 for b in (3, 6, 9) if f >= b)
    if f >= 20:
        left = 3
    mana_row(c, g, mx, my, left if f < 20 else min(3, f - 19), total=3, t=t)
    wx, wy = MM_WALL
    bricks = ((wx - 9, wy + 10, 3), (wx + 9, wy + 10, 6), (wx, wy + 1, 9))
    for i, (bxx, byy, born) in enumerate(bricks):
        a = f - born
        px0 = mx + (i - 1) * 7
        if 0 <= a <= 2:                                          # the crystal flies up and grows
            u = (a + 1) / 3.0
            x, y = lerp(px0, bxx, u), lerp(my, byy, u) - math.sin(u * math.pi) * 6
            if a < 2:
                mana_drop(c, g, x, y, size=1.0 + a * 0.6, gain=1.3)
            else:
                mana_brick(c, g, bxx, byy, 6, 4, 1.0, gain=1.6)
                star4(c, g, bxx, byy - 4, 4, core=K['white'], col=KG['mana3'], edge=KG['mana2'], light=LG['mana'])
        elif a > 2 and f <= 19:
            mana_brick(c, g, bxx, byy, 6, 4, 1.0)
        elif a > 2 and f <= 21:
            k = 1 - (f - 19) / 3.0
            mana_brick(c, g, bxx, byy, 6 * k + 0.5, 4 * k + 0.5, k)
        if 0 <= f - born - 2 <= 18 and f <= 21:
            pass
    n = sum(1 for _, _, b in bricks if f >= b + 2)
    if 5 <= f <= 21:
        ward_rings(c, g, wx, wy + 5, min(3, f - 5), size=6 + 5 * n, life=20)
    if f in (5, 8, 11):
        star4(c, g, wx, wy - 8 - n * 2, 4, core=K['white'], col=K['cyan3'], edge=K['cyan2'])
    if 20 <= f <= 23:
        converge(c, g, f, mx, my, 20, 4, 951, 8, 14, (KG['mana3'], KG['mana2']), LG['mana'])
    motes(c, g, t, 953, 7, (4, 8, 84, 48), KG['mana3'], K['violet3'], LG['mana'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Ola
OL_SIGILS = ((52.0, 26.0), (66.0, 36.0), (80.0, 24.0))


def ola_frame(f):
    """6 damage and 1 Agua to all enemies: a wave rises out of the sea, rolls over the three sigils from left to right
    and drains away, leaving a drop on each."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    sea_cliff(c, g, t, moon=(30, 12))
    hits = (9, 11, 13)
    for i, (sx, sy) in enumerate(OL_SIGILS):
        a = f - hits[i]
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=a if 0 <= a <= 4 else -99, r=5.0)
    front = {3: 4, 4: 10, 5: 16, 6: 22, 7: 30, 8: 38, 9: 48, 10: 56, 11: 64, 12: 72, 13: 80, 14: 88, 15: 96}.get(f)
    hgt = {3: 6, 4: 12, 5: 18, 6: 24, 7: 28, 8: 30, 9: 30, 10: 30, 11: 28, 12: 26, 13: 22, 14: 16, 15: 10}.get(f, 0)
    if front is not None:
        xs = c.x - front
        crest = 50 - hgt
        top = np.where(xs <= 0, crest + np.clip(-xs, 0, None) * 0.55 + np.sin(c.x * 0.4 + t * 8 * math.pi) * 1.2, 99)
        curl = (xs > 0) & (xs < 7) & (np.hypot(xs - 2, c.y - crest - 4) <= 5) & (c.y >= crest - 1)
        body = ((c.y >= top) | curl) & (c.y <= 52) & (c.x >= front - 60)
        hole = (xs > -1) & (xs < 5) & (np.hypot(xs - 2, c.y - crest - 4) <= 2.5)
        body &= ~hole
        c.put(outline_mask(body) & (c.y < 52), KG['sea0'])
        c.put(body, KG['aqua1'])
        c.put(body & (c.y < top + 4), KG['aqua2'])
        c.put(body & ((c.y < top + 1.5) | (curl & (c.y < crest + 1))), KG['aqua4'])
        foam = body & (((c.x * 3 + c.y * 5 + f * 7) % 11) < 1.5) & (c.y < top + 6)
        c.put(foam, K['white'])
        g.add(body & (c.y < top + 4), LG['aqua'], 0.35)
        sparks(c, g, f, f - 1, front, crest, 961 + f, 6, (0.6, 1.6), 4, AQUA_SPARKS, LG['aqua'], gravity=0.25,
               spread=(0.2, 2.2), gain=0.7)
    for i, (sx, sy) in enumerate(OL_SIGILS):
        a = f - hits[i]
        if a == 0:
            star4(c, g, sx, sy, 6, core=K['white'], col=KG['aqua4'], edge=KG['aqua3'], light=LG['aqua'], gain=1.2)
        if a >= 2 and f <= 22:
            elem_pips(c, g, sx, sy - 9, 'water', 1, t, age=a - 2, s=0.9)
        for j in range(3):                                         # it drips off the sigil afterwards
            b = a - 3 - j * 2
            if 0 <= b <= 3:
                m = c.pixel(sx - 3 + j * 3, sy + 4 + b * 2)
                c.put(m, KG['aqua3'])
                g.add(m, LG['aqua'], 0.3)
    motes(c, g, t, 963, 6, (4, 8, 84, 48), KG['aqua3'], K['cyan3'], LG['aqua'], gain=0.35)
    vignette(c, 0.72)
    if f == 9:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Piel de Granito
PG_STONE = (24.0, 34.0)
PG_SIGIL = (66.0, 26.0)


def granite_stele(c, g, x, y, t, glow=0.0, flash=0.0):
    """A granite stele on her rune circle: speckled stone, a carved rune that glows with `glow`."""
    m = c.poly([(x - 7, 52), (x - 6, y - 10), (x - 3, y - 14), (x + 3, y - 14), (x + 6, y - 10), (x + 7, 52)])
    c.put(outline_mask(m), K['ink'])
    c.put(m, KG['rock2'])
    c.put(m & (c.x < x - 2), KG['rock3'])
    c.put(m & (c.x > x + 4), KG['rock1'])
    speck = m & (((c.x * 7 + c.y * 13) % 9) < 1)
    c.put(speck, KG['clay3'], 0.8)
    dd = np.abs(c.x - x) / 3.5 + np.abs(c.y - y + 1) / 5.0                 # an earth rune: a lozenge round a dot
    rn = m & ((np.abs(dd - 1) * 3.5 <= 0.6) | c.disc(x, y - 1, 0.9) | (np.abs(c.x - x) <= 0.5) & (c.y > y + 4.5) & (c.y < y + 8))
    c.put(rn, KG['clay5'] if glow > 0.5 else KG['clay3'])
    g.add(rn, LG['clay'], 0.3 + 0.9 * glow)
    if flash > 0:
        c.put(m, K['white'], flash * 0.6)
    return m


def piel_granito_frame(f):
    """A power: every reaction she provokes gives her 4 block. On the circle stands a granite stele; on the sigil a
    flame and a stone react, the pink spark flies to the stele, its rune flares and plates of granite fly off it into a
    stone-rimmed ward."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, moon=True)
    x, y = PG_STONE
    sx, sy = PG_SIGIL
    react = 6
    power_ring(c, g, x, 53, 14, 2.6, t, 0.8, col=KG['clay3'], light=LG['clay'])
    foe_sigil(c, g, sx, sy, t, hit=(f - react) if react <= f <= react + 4 else -99, r=6.0)
    if f < react - 1:
        elem_pips(c, g, sx - 4, sy - 12, 'fire', 1, t)
        if f >= 2:
            elem_pips(c, g, sx + 4, sy - 12, 'earth', 1, t, age=f - 2)
    reaction_burst(c, g, sx, sy - 12, f - react + 1, 'fire', 'earth', size=0.9)
    reaction_sparks(c, g, f, react, sx, sy - 12, 971)
    if 7 <= f <= 9:                                                # the reaction's spark flies to the stele
        u = (f - 6) / 3.0
        px_, py_ = lerp(sx, x, u), lerp(sy - 12, y - 6, u) - math.sin(u * math.pi) * 8
        qu = u - 0.3
        comet(c, g, px_, py_, lerp(sx, x, qu), lerp(sy - 12, y - 6, qu) - math.sin(qu * math.pi) * 8,
              (KG['pink1'], KG['pink3'], KG['pink4']), LG['pink'], r=1.8)
    glow = {10: 1.0, 11: 1.0, 12: 0.9, 13: 0.8, 14: 0.7}.get(f, 0.25)
    granite_stele(c, g, x, y, t, glow, flash=0.5 if f == 10 else 0.0)
    if f == 10:
        star4(c, g, x, y - 4, 6, core=K['white'], col=KG['clay5'], edge=KG['clay3'], light=LG['clay'], gain=1.2)
    for i in range(4):                                             # granite plates fly off into the ward
        a = f - 11
        ang = i / 4 * 2 * math.pi + 0.8
        if 0 <= a <= 3:
            r = 4 + a * 4
            px_, py_ = x + math.cos(ang) * r, y - 2 + math.sin(ang) * r * 0.8
            pl = stone_mask(c, px_, py_, 2.2, 1.6)
            c.put(outline_mask(pl), K['ink'])
            c.put(pl, KG['rock3'])
            c.put(pl & (c.x < px_), KG['clay3'])
    ward_rings(c, g, x, y - 2, f - 13, size=14, life=10)
    if 14 <= f <= 22:
        rim = (np.abs(np.abs(c.x - x) / 19 + np.abs(c.y - y + 2) / 15.2 - 1) * 19 <= 1.2) & (((c.x + c.y) % 5) < 2)
        c.put(rim, KG['rock3'], 1 - max(0, f - 18) / 5)
    motes(c, g, t, 973, 6, (4, 8, 84, 48), KG['clay4'], KG['pink3'], LG['clay'], gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Vapor Hirviente
VH_KETTLE = (20.0, 44.0)
VH_SIGIL = (66.0, 28.0)
VH_MANA = (14.0, 18.0)


def kettle(c, g, x, y, t, boil=0.0):
    """An iron kettle on a little fire: round belly, lid, spout towards the right."""
    belly = (((c.x - x) / 8.0) ** 2 + ((c.y - y) / 6.0) ** 2) <= 1
    lid = (np.abs(c.x - x) <= 4) & (np.abs(c.y - (y - 6.5)) <= 1) | c.disc(x, y - 8.5 + (0.7 if boil > 0.5 and int(t * 48) % 2 else 0), 1.2)
    spout = c.poly([(x + 6, y - 1), (x + 13, y - 7), (x + 14, y - 6), (x + 7, y + 2)])
    handle = (np.abs(np.hypot(c.x - x, c.y - (y - 6)) - 6) <= 0.6) & (c.y < y - 7)
    m = belly | lid | spout | handle
    c.put(outline_mask(m), K['ink'])
    c.put(m, KG['rock1'])
    c.put(m & ((c.x - x) + (c.y - y) < -2), KG['rock3'])
    c.put(belly & (c.y > y + 3), KG['rock0'])
    c.put(c.pixel(x - 4, y - 2), K['steel3'])
    flame(c, g, x, y + 9, 3.5 + 1.5 * boil, 4.0, t, 0.2, sway_amp=0.6)
    for xx in (x - 6, x + 6):
        c.put(c.line(xx, y + 6, xx - (1 if xx < x else -1) * 2, 52), KG['rock1'])
    return x + 14, y - 7


def vapor_hirviente_frame(f):
    """4 damage and 2 Agua; Reacción: +1 mana. Her kettle boils, spits a jet of boiling water at the burning enemy,
    fire and water react in steam and a mana crystal condenses out of the steam back to her."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    wizard_tower(c, g, t, window=(46, 18))
    sx, sy = VH_SIGIL
    jet0, hit, react = 5, 8, 10
    foe_sigil(c, g, sx, sy, t, hit=(f - hit) if f >= hit else -99, r=6.0)
    if f < react or f >= 22:
        elem_pips(c, g, sx, sy - 12, 'fire', 2, t, a=1.0 if f < react else 0.5)
    boil = {2: 0.4, 3: 0.7, 4: 1.0, 5: 1.0, 6: 1.0, 7: 1.0, 8: 0.8, 9: 0.6}.get(f, 0.2)
    nx, ny = kettle(c, g, *VH_KETTLE, t, boil)
    if boil > 0.3:
        smoke(c, f, max(0, f - 3), nx, ny - 2, 3, 6, seed=981 + f % 4, spread=1.0, rise=1.2, big=0.8, cols=(K['steel1'], K['steel3']))
    if jet0 <= f <= hit:                                            # the jet of boiling water
        reach = (f - jet0 + 1) / (hit - jet0 + 1)
        for i in range(int(16 * reach)):
            u = i / 16
            x = lerp(nx, sx - 3, u)
            y = lerp(ny, sy - 8, u) - math.sin(u * math.pi) * 9
            m = c.disc(x, y, 1.2 - 0.4 * u)
            c.put(m, KG['aqua3'] if i % 3 else K['white'])
            g.add(m, LG['aqua'], 0.6)
    if hit <= f < react:
        elem_pips(c, g, sx + 8, sy - 12, 'water', 2, t, age=f - hit)
    reaction_burst(c, g, sx, sy - 12, f - react + 1, 'fire', 'water')
    reaction_sparks(c, g, f, react, sx, sy - 12, 983)
    smoke(c, f, react, sx, sy - 12, 7, 9, seed=985, spread=5, cols=(K['steel1'], K['steel3']))
    # Reacción: +1 mana — a crystal condenses out of the steam and floats to her row
    mx, my = VH_MANA
    a = f - react - 2
    if 0 <= a <= 5:
        u = ease_in_out(a / 5.0)
        mana_drop(c, g, lerp(sx, mx, u), lerp(sy - 16, my, u) - math.sin(u * math.pi) * 6, size=1.0, gain=1.2)
    mana_row(c, g, mx, my, 1 if react + 8 <= f <= 22 else 0, total=1, t=t)
    if f == react + 8:
        star4(c, g, mx, my, 4, core=K['white'], col=KG['mana3'], edge=KG['mana2'], light=LG['mana'])
    motes(c, g, t, 987, 6, (4, 8, 84, 48), KG['aqua3'], KG['pink3'], LG['aqua'], gain=0.35)
    vignette(c, 0.72)
    return c, g


ILLUSTRATIONS = {
    'burbuja': burbuja_frame,
    'ciclon': ciclon_frame,
    'concentracion': concentracion_frame,
    'hechizo_menor': hechizo_menor_frame,
    'llamarada': llamarada_frame,
    'muro_mana': muro_mana_frame,
    'ola': ola_frame,
    'piel_granito': piel_granito_frame,
    'vapor_hirviente': vapor_hirviente_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
