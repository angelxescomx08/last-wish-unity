"""Animated pixel-art illustrations for the mage's loot cards, third batch: the 11 rares (88x64, 24 frames at 12 fps,
seamless loop). Same vocabulary as mage_pool_art.py and docs/art-style.md.
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, frac, gradient_bg, vignette, star4, motes, outline_mask
from mage_art import twinkling_stars, sparks, ellipse_ring, flame, paint_flame
from warrior_art import shake, dust_puffs, falling_sparks
from rogue_pool_art import mana_drop, speed_lines, converge
from rogue_pool_art_3 import plus_marks, rising_card
from rogue_pool_art_4 import comet
from rogue_pool_art_5 import power_ring
from warrior_pool_art import foe_sigil, contact_shadow, floor_slabs
from mage_pool_art import (KG, LG, PINK, FIRE_SPARKS, AQUA_SPARKS, CLAY_SPARKS, AIR_SPARKS, lerp, ward_rings,
                           tear_mask, stone_mask, swirl_mask, elem_glyph, elem_pips, reaction_burst, reaction_sparks,
                           mana_row, spend, smoke, fire_burst, bolt_lightning, wizard_tower, night_badlands, sea_cliff,
                           windy_heath, arcane_hall, rock)


def storm_sky(c, g, t, flash=0.0, low=34):
    """A storm at night: heavy clouds rolling, a far ridge, sheets of rain; `flash` lights it all up."""
    gradient_bg(c, KG['storm0'], KG['storm1'], K['night1'], 0.5)
    for i, (y, sp) in enumerate(((6, 1), (12, -1), (18, 1))):
        off = (t * sp * 2 * 13) % 26
        band = (c.y >= y - 3) & (c.y <= y + 3 + np.sin((c.x + off) * 0.25) * 2)
        c.put(band, KG['storm1'] if i % 2 else KG['storm2'])
        c.put(band & ~shift(band, 0, -1), KG['storm3'], 0.6)
    ridge = c.poly([(0, low + 6), (14, low + 2), (30, low + 5), (48, low), (66, low + 4), (88, low + 1), (88, 64), (0, 64)])
    c.put(ridge, K['vio0'])
    c.put(ridge & ~shift(ridge, 0, 1), K['vio2'])
    if flash > 0:
        c.put(c.y < low + 4, KG['storm3'], 0.5 * flash)
        g.add(c.y < 30, L['blue'], 0.15 * flash)


def falling_chevrons(c, g, f, x, y, born, life, col, light, count=2):
    """Small v marks that sink and fade: an enemy left Débil (it hits softer)."""
    age = f - born
    if not 0 <= age <= life:
        return
    k = 1 - age / (life + 1)
    for i in range(count):
        a = age - i * 1.5
        if a < 0:
            continue
        cy = y + a * 1.5
        cx = x + (i - (count - 1) / 2) * 5
        m = c.line(cx - 2, cy - 2, cx, cy) | c.line(cx, cy, cx + 2, cy - 2)
        c.put(m, col, min(1.0, k * 1.4))
        g.add(m, light, 0.7 * k)


# ---------------------------------------------------------------------------------------- Arremetida
AR_SIGIL = (72.0, 30.0)
AR_RINGS = (14.0, 26.0, 38.0)


def arremetida_frame(f):
    """14 damage: three runic rings line up in the air, a lance of arcane light forms in the first and drives through
    the other two into the sigil, which shatters."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=0.4)
    sx, sy = AR_SIGIL
    hit = 11
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=7.0)
    for i, rx in enumerate(AR_RINGS):                              # the rings appear one by one, flare as it passes
        a = f - (1 + i * 2)
        on = 0.0 if a < 0 else min(1.0, (a + 1) / 2.0)
        if f >= 17:
            on *= max(0.0, 1 - (f - 16) / 6.0)
        flare = 1.0 if f == 9 + (i > 0) else 0.0
        if on <= 0:
            continue
        ring = ellipse_ring(c, rx, sy, 2.8, 9 - i * 1.2, 0.55)
        ang = np.arctan2(c.y - sy, c.x - rx)
        tick = ring & (((ang / (2 * math.pi) * 12 + t * 4 * (1 if i % 2 else -1)) % 1) < 0.35)
        c.put(ring, K['violet2'], on)
        c.put(tick | (ring & (flare > 0)), K['cyan3'], on)
        g.add(ring, L['violet'], 0.4 * on + 0.8 * flare)
    if 6 <= f <= 8:                                                # the lance forms in the first ring
        k = (f - 5) / 3.0
        lance = (np.abs(c.y - sy) <= 1.2 * k) & (c.x >= AR_RINGS[0] - 2) & (c.x <= AR_RINGS[0] + 10 * k)
        c.put(lance, K['cyan3'])
        c.put(lance & (np.abs(c.y - sy) < 0.5), K['white'])
        g.add(lance, L['cyan'], 0.9)
        converge(c, g, f, AR_RINGS[0], sy, 6, 3, 1001, 8, 10, (K['cyan4'], K['violet3']), L['cyan'])
    elif 9 <= f <= 12:
        tip = {9: 44, 10: 62, 11: sx, 12: sx}[f]
        tail = {9: AR_RINGS[0], 10: AR_RINGS[1], 11: AR_RINGS[2], 12: 56}[f]
        dx = c.x - tail
        L_ = max(1.0, tip - tail)
        w = 2.2 * np.clip(dx / L_, 0, 1) ** 0.5
        head = (c.x >= tip - 5) & (c.x <= tip + 1) & (np.abs(c.y - sy) <= np.clip((tip + 1 - c.x) * 0.6, 0, 3))
        shaft = (c.x >= tail) & (c.x <= tip - 4) & (np.abs(c.y - sy) <= w + 0.3)
        m = head | shaft
        c.put(outline_mask(m), K['violet1'])
        c.put(m, K['cyan2'])
        c.put(m & (np.abs(c.y - sy) < 0.8), K['white'])
        g.add(m, L['cyan'], 1.0)
        speed_lines(c, g, tip - 8, sy, 1, 0, 1, 1003 + f, count=6, spread=7, length=(8, 14), back=4)
    if 0 <= age <= 4:
        star4(c, g, sx - 2, sy, {0: 12, 1: 9, 2: 6, 3: 4, 4: 2}[age], core=K['white'], col=K['cyan4'], edge=K['violet3'], gain=1.5)
        rr = np.hypot(c.x - sx, (c.y - sy) * 1.1)
        band = np.abs(rr - (4 + age * 4)) <= 0.7
        c.put(band, K['cyan3'], 1 - age / 5)
        g.add(band, L['cyan'], 0.9 * (1 - age / 5))
    for i in range(6):                                             # the sigil's shards
        a = f - hit
        if 1 <= a <= 6:
            ang = i / 6 * 2 * math.pi + 0.3
            x, y = sx + math.cos(ang) * a * 2.4, sy + math.sin(ang) * a * 2.0 + 0.2 * a * a
            sh = c.line(x - 1, y, x + 1, y - 1)
            c.put(sh, KP_CRIM, 1 - a / 7)
    sparks(c, g, f, hit, sx, sy, 1005, 14, (1.2, 3.2), 8, (K['cyan4'], K['cyan3'], K['violet2']), L['cyan'], gravity=0.12)
    motes(c, g, t, 1007, 7, (4, 8, 84, 48), K['cyan3'], K['violet3'], L['cyan'], gain=0.4)
    vignette(c, 0.72)
    if f == hit:
        shake(c, g, 1, 0)
    return c, g


KP_CRIM = hexc('#e0405a')


# ---------------------------------------------------------------------------------------- Avivar
AV_SIGIL = (58.0, 30.0)


def avivar_frame(f):
    """It doubles the enemy's Fuego: a gust of wind fans the two flames on the sigil, they roar up and split, and four
    flames burn there."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, lava=1.0)
    sx, sy = AV_SIGIL
    fan, split = 4, 9
    burn = 0.0 if f < split else min(1.0, (f - split + 1) / 3.0) * (1.0 if f < 21 else 0.5)
    foe_sigil(c, g, sx, sy, t, hit=(f - split) if split <= f <= split + 4 else -99, r=6.5)
    if fan <= f <= 10:                                              # the gust: swirls blowing in from the left
        u = (f - fan) / 6.0
        for j in range(3):
            x = lerp(6, sx - 6, u) - j * 7
            y = sy - 14 + j * 4 + math.sin(u * 6 + j) * 2
            sw = swirl_mask(c, x, y, 3.5, t * 3 + j * 0.3)
            c.put(sw, KG['air3'], 0.9)
            g.add(sw, LG['air'], 0.5)
            ln = c.line(x - 4, y + 1, x - 14, y + 2)
            c.put(ln, KG['air2'], 0.7)
    n = 2 if f < split else 4
    if f < split:
        roar = {6: 1.25, 7: 1.5, 8: 1.7}.get(f, 1.0)
        elem_pips(c, g, sx, sy - 12, 'fire', 2, t, s=roar, spacing=6 * roar)
    else:
        elem_pips(c, g, sx, sy - 12, 'fire', 4, t, age=(f - split) * 2, s=1.0 + 0.3 * burn, spacing=6)
    if f == split:
        star4(c, g, sx, sy - 12, 8, core=K['white'], col=KG['fire4'], edge=KG['fire3'], light=LG['fire'], gain=1.4)
        fire_burst(c, g, sx, sy - 12, 0, r=6)
    sparks(c, g, f, split, sx, sy - 12, 1011, 12, (0.8, 2.2), 8, FIRE_SPARKS, LG['ember'], gravity=-0.05)
    if burn > 0:                                                    # the sigil burns: heat shimmer rising off it
        for i in range(5):
            u = frac(t * 3 + i * 0.2)
            m = c.pixel(sx - 8 + i * 4, sy - 16 - u * 12)
            c.put(m, KG['fire3'], burn * (1 - u))
            g.add(m, LG['ember'], 0.6 * burn * (1 - u))
        smoke(c, f, split + 2, sx, sy - 18, 4, 9, seed=1013, spread=4)
    motes(c, g, t, 1015, 8, (4, 8, 84, 48), KG['fire4'], KG['air3'], LG['ember'], gain=0.45)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Barrera Mágica
BM_C = (36.0, 34.0)


def crystal_shard(c, g, x, base, h, w, lean, k=1.0, flash=0.0):
    """A tall pane of magic crystal growing out of the floor: pointed top, a lit edge, glowing."""
    if h < 1:
        return np.zeros((AH, AW), bool)
    u = np.clip((base - c.y) / h, 0, 1)
    cx = x + lean * u
    m = (c.y <= base) & (c.y >= base - h) & (np.abs(c.x - cx) <= w * (1 - u ** 3))
    c.put(outline_mask(m), K['ink'])
    c.put(m, K['violet1'])
    c.put(m & (c.x < cx), K['violet2'])
    c.put(m & (c.x < cx - w * 0.5), K['cyan2'])
    c.put(m & (np.abs(c.x - cx + w * 0.25) < 0.5) & (u > 0.2), K['cyan4'])
    if flash > 0:
        c.put(m, K['white'], flash)
    g.add(m, L['cyan'], 0.35 * k + flash)
    return m


def barrera_magica_frame(f):
    """10 block and draw 1: panes of magic crystal grow out of the floor in an arc, a ward closes over them, and a card
    rises out of their light."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=0.7)
    cx, cy = BM_C
    shards = ((cx - 14, 13, 3.2, -2.5, 2), (cx - 6, 20, 3.6, -1.0, 3), (cx + 3, 24, 4.0, 0.5, 4),
              (cx + 12, 19, 3.6, 1.5, 5), (cx + 19, 12, 3.0, 2.5, 6))
    for i, (x, h, w, lean, born) in enumerate(shards):
        a = f - born
        if f >= 20:
            k = max(0.0, 1 - (f - 19) / 4.0)
        elif a < 0:
            k = 0.0
        else:
            k = min(1.0, ease_out((a + 1) / 3.0))
        crystal_shard(c, g, x, 52, h * k, w, lean, k, flash=0.6 if a == 0 else 0.0)
        if a == 0:
            star4(c, g, x, 52 - h, 3, core=K['white'], col=K['cyan3'], edge=K['cyan2'])
        sparks(c, g, f, born, x, 51, 1021 + i, 5, (0.6, 1.4), 5, (K['cyan4'], K['cyan3'], K['violet2']), L['cyan'], gravity=0.15, spread=(0.3, 2.8), gain=0.6)
    ward_rings(c, g, cx + 2, cy, f - 8, size=16, life=13)
    if f == 9:
        star4(c, g, cx + 2, cy - 18, 5, core=K['white'], col=K['cyan3'], edge=K['cyan2'])
    rising_card(c, g, f, 13, 74, 46, 20, life=8, seed=31)
    motes(c, g, t, 1027, 7, (4, 8, 84, 48), K['cyan3'], K['violet3'], L['cyan'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Capa de Hierro
CH_CLOAK = (34.0, 30.0)


def iron_cloak(c, g, x, y, t, close=1.0, ripple=0.0, flash=0.0):
    """Her travelling cloak hung from its clasp, made of overlapping iron scales: a hood fallen back, the hem splaying
    open as `close` drops; scales light in a wave with `ripple` (0..1 down the cloak)."""
    hood = c.disc(x, y - 14, 5) & (c.y >= y - 17)
    hw = lambda yy: 4.5 + (yy - (y - 12)) * (0.32 + 0.22 * (1 - close))
    body = (c.y >= y - 12) & (c.y <= y + 20) & (np.abs(c.x - x - np.sin((c.y - y) * 0.25 + t * 4 * math.pi) * 0.6 * (c.y > y) ) <= hw(c.y))
    hem = body & (c.y > y + 17) & (((c.x + 2) % 5) < 2)
    m = (body & ~hem) | hood
    c.put(outline_mask(m), K['ink'])
    c.put(m, KG['iron1'])
    row = np.floor((c.y - y + 12) / 3)
    scale = (((c.x - x) + row * 1.5) % 3)
    c.put(m & (scale < 1.0), KG['iron2'])
    c.put(m & (scale < 0.5) & (c.x < x), KG['iron3'])
    c.put(m & (((c.y - y + 12) % 3) < 0.7), KG['iron0'])
    c.put(hood & (c.disc(x, y - 13, 2.5)), KG['iron0'])
    if ripple > 0:
        ry = y - 12 + ripple * 32
        lit = m & (np.abs(c.y - ry) <= 1.5) & (scale < 1.0)
        c.put(lit, K['steel4'])
        g.add(lit, L['white'], 0.5)
    clasp = c.disc(x, y - 11, 1.6)
    c.put(clasp, KP_GOLD)
    c.put(c.pixel(x, y - 11), K['cyan3'])
    g.add(clasp, L['cyan'], 0.5)
    if flash > 0:
        c.put(m, K['white'], flash)
    return m


KP_GOLD = hexc('#c09a52')


def capa_hierro_frame(f):
    """11 block and draw 1: her iron cloak hangs on its peg, its scales close up one row after another with a ripple
    of light, a ward settles over it and a card rises."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    wizard_tower(c, g, t, window=(70, 18))
    x, y = CH_CLOAK
    peg = c.rect(int(x) - 1, int(y) - 21, int(x) + 1, int(y) - 19) | c.rect(int(x), int(y) - 19, int(x), int(y) - 17)
    c.put(peg, KG['shelf2'])
    close = 0.0 if f < 3 else min(1.0, (f - 2) / 4.0)
    if f >= 20:
        close = max(0.0, 1 - (f - 19) / 4.0)
    ripple = (f - 3) / 5.0 if 3 <= f <= 8 else 0.0
    iron_cloak(c, g, x, y, t, close, ripple, flash=0.4 if f == 8 else 0.0)
    if f == 8:
        star4(c, g, x - 4, y - 8, 5, core=K['white'], col=K['steel4'], edge=K['steel3'], light=L['white'])
    ward_rings(c, g, x, y + 2, f - 8, size=17, life=13)
    rising_card(c, g, f, 12, 58, 46, 22, life=8, seed=32)
    sparks(c, g, f, 8, x, y + 4, 1031, 8, (0.6, 1.6), 6, (K['steel4'], K['steel3'], K['steel1']), L['white'], gravity=0.15, gain=0.5)
    motes(c, g, t, 1033, 6, (4, 8, 84, 48), K['steel3'], K['cyan3'], L['white'], gain=0.3)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Corriente Ascendente
CO_VENT = (38.0, 52.0)
CO_MANA = (72.0, 57.0)


def updraft(c, g, x, base, top, t, k=1.0, w=9.0):
    """A column of rising air: wavy streaks climbing between `base` and `top`, wider at the top."""
    if k <= 0:
        return
    for i in range(7):
        ph = i * 0.37
        u0 = frac(t * 3 + ph)
        y = lerp(base, top, u0)
        span = w * (0.5 + 0.5 * (base - y) / max(1, base - top))
        xx = x + math.sin((u0 * 2 + ph) * math.pi * 2) * span * 0.6
        ln = c.line(xx, y, xx + math.sin((u0 * 2 + ph + 0.1) * math.pi * 2) * 1.5, y - 5)
        c.put(ln, KG['air3'] if i % 2 else KG['air2'], k)
        g.add(ln, LG['air'], 0.5 * k)
    col = (np.abs(c.x - x) <= w * (0.5 + 0.5 * np.clip((base - c.y) / max(1, base - top), 0, 1))) & (c.y <= base) & (c.y >= top)
    c.put(col, KG['air1'], 0.12 * k)


def corriente_frame(f):
    """Draw 1 and +1 mana; Vacío: draw 2 more. She pays her last crystal (the void wakes), an updraft rises from a vent
    in the floor and carries a card up; with Vacío two more ride it, and last a mana crystal that fills her row again."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    windy_heath(c, g, t)
    vx, vy = CO_VENT
    mx, my = CO_MANA
    paid = 1
    back = 18
    void = 0.0 if f < paid else (min(1.0, (f - paid + 1) / 3.0) if f < back else max(0.0, 1 - (f - back + 1) / 3.0))
    mana_row(c, g, mx, my, 0 if paid <= f < back + 1 else 1, total=1, void=void, t=t)
    spend(c, g, f, paid, mx, my, seed=1041)
    grate = (np.abs(c.x - vx) <= 7) & (np.abs(c.y - vy) <= 1.2)
    c.put(outline_mask(grate), K['ink'])
    c.put(grate, KP_IRON)
    c.put(grate & ((np.floor(c.x) % 3) == 0), K['ink'])
    k = {2: 0.4, 3: 0.8}.get(f, 1.0 if 4 <= f <= 19 else max(0.0, 1 - (f - 19) / 3.0) if f > 19 else 0.0)
    updraft(c, g, vx, vy - 1, 6, t, k)
    rising_card(c, g, f, 4, vx, vy - 4, 14, life=8, seed=41)
    rising_card(c, g, f, 8, vx - 8, vy - 4, 16, life=8, seed=42)
    rising_card(c, g, f, 10, vx + 8, vy - 4, 16, life=8, seed=43)
    a = f - 14                                                      # the mana crystal rides it up and drops into her row
    if 0 <= a <= 4:
        u = ease_in_out(a / 4.0)
        mana_drop(c, g, lerp(vx, mx, u), lerp(vy - 8, my, u) - math.sin(u * math.pi) * 18, gain=1.2)
    if f == back:
        star4(c, g, mx, my, 4, core=K['white'], col=KG['mana3'], edge=KG['mana2'], light=LG['mana'])
    motes(c, g, t, 1043, 7, (4, 8, 84, 48), KG['air3'], KG['mana3'], LG['air'], gain=0.4)
    vignette(c, 0.72)
    return c, g


KP_IRON = hexc('#3a3a52')


# ---------------------------------------------------------------------------------------- Diluvio
DI_SIGILS = ((22.0, 34.0), (44.0, 40.0), (66.0, 34.0))
DI_MANA = (44.0, 58.0)


def diluvio_frame(f):
    """4 Agua to all; Vacío: 10 damage to all. Rain pours from the storm over the three sigils and each soaks up four
    drops; she has spent all her mana (the void wakes) and the sky breaks: a torrent crashes on each one."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    flash = 1.0 if f in (11, 12) else 0.0
    storm_sky(c, g, t, flash, low=36)
    paid = 1
    void = 0.0 if f < paid else min(1.0, (f - paid + 1) / 3.0) * (1.0 if f < 21 else 0.4)
    mana_row(c, g, DI_MANA[0], DI_MANA[1], 3 if f < paid else 0, total=3, void=void, t=t)
    for i in range(3):
        spend(c, g, f, paid, DI_MANA[0] + (i - 1) * 7, DI_MANA[1], seed=1051 + i)
    torrent = 12
    for i, (sx, sy) in enumerate(DI_SIGILS):
        a = f - torrent - i
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=a if 0 <= a <= 4 else -99, r=5.0)
        n = min(4, max(0, (f - 3 - i) // 2 + 1)) if f >= 3 else 0
        if f <= 22 and n:
            elem_pips(c, g, sx, sy - 9, 'water', n, t, age=99, spacing=4, s=0.75)
    # the rain: slanted streaks over the whole picture
    rng = np.random.default_rng(1053)
    dens = 0.5 if f < 3 else 1.0
    for i in range(40):
        x0, ph = rng.uniform(-10, 98), rng.random()
        u = frac(t * 4 + ph)
        x, y = x0 + u * 6, -4 + u * 60
        if rng.random() > dens or y > 52:
            continue
        ln = c.line(x, y, x - 1.5, y - 4)
        c.put(ln, KG['aqua2'] if i % 3 else KG['aqua3'], 0.8)
        g.add(ln, LG['aqua'], 0.15)
    for i, (sx, sy) in enumerate(DI_SIGILS):                        # Vacío: the torrent
        a = f - torrent - i
        if -1 <= a <= 3:
            w = {-1: 2, 0: 4, 1: 5, 2: 4, 3: 2}[a]
            col_m = (np.abs(c.x - sx) <= w) & (c.y <= sy + 2) & (c.y >= 0)
            c.put(col_m, KG['aqua2'])
            c.put(col_m & (np.abs(c.x - sx + w * 0.4) < 1), KG['aqua4'])
            g.add(col_m, LG['aqua'], 0.5)
        if a == 0:
            star4(c, g, sx, sy, 7, core=K['white'], col=KG['aqua4'], edge=KG['aqua3'], light=LG['aqua'], gain=1.3)
        sparks(c, g, f, torrent + i, sx, sy + 2, 1055 + i, 10, (1.0, 2.6), 6, AQUA_SPARKS, LG['aqua'], gravity=0.3, spread=(0.2, 2.9))
        if 0 <= a <= 3:
            plus_marks(c, g, sx + 7, sy - 2, a, count=2, col=KG['aqua4'], light=LG['aqua'])
    motes(c, g, t, 1057, 5, (4, 8, 84, 48), KG['aqua3'], K['violet3'], LG['aqua'], gain=0.3)
    vignette(c, 0.72)
    if f == torrent:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Embestida
EM_SIGIL = (74.0, 30.0)


def spirit_ram(c, g, x, y, t, a=1.0, gain=1.0):
    """The head of a spectral ram seen side on, facing right: a long muzzle, a curled horn, a burning eye, its mane of
    light trailing back."""
    head = (((c.x - x) / 7.5) ** 2 + ((c.y - y) / 5.0) ** 2) <= 1
    muzzle = (((c.x - x - 6) / 5.0) ** 2 + ((c.y - y - 2) / 3.4) ** 2) <= 1
    horn = swirl_mask(c, x - 2, y - 2, 6.0, 0.15, w=1.4)
    mane = (c.x < x - 3) & (c.x > x - 16) & (np.abs(c.y - y - np.sin((c.x + t * 60) * 0.5) * 1.5) <= 4.5 * np.clip((c.x - x + 16) / 13, 0, 1))
    m = head | muzzle | mane
    c.put(outline_mask(m | horn), K['violet0'], a)
    c.put(mane, K['violet1'], a)
    c.put(mane & ((np.floor(c.x * 0.5 + c.y) % 3) == 0), K['violet2'], a)
    c.put(head | muzzle, K['violet2'], a)
    c.put((head | muzzle) & (c.y < y - 1), K['violet3'], a)
    c.put(horn, KG['clay3'], a)
    c.put(horn & (c.y < y - 4), KG['clay5'], a)
    eye = c.disc(x + 2, y - 1.5, 1.0)
    c.put(eye, K['white'], a)
    c.put(c.pixel(x + 10, y + 2), K['violet0'], a)
    g.add(m, L['violet'], 0.45 * a * gain)
    g.add(eye, L['white'], 0.8 * a)
    return m | horn


def embestida_frame(f):
    """12 damage: a spectral ram gathers on her rune circle, lowers its horns and charges the sigil, which cracks."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, moon=True)
    sx, sy = EM_SIGIL
    hit = 11
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=7.0)
    power_ring(c, g, 18, 52, 12, 2.4, t, 0.7)
    xs = {6: 19, 7: 17, 8: 24, 9: 40, 10: 56, 11: 62, 12: 58, 13: 52}
    if f <= 5 or f >= 17:
        k = min(1.0, (f + 1) / 5.0) if f <= 5 else (f - 16) / 7.0
        converge(c, g, f, 20, 34, 0 if f <= 5 else 17, 6, 1061, 8, 12, (K['violet4'], K['violet2']), L['violet'])
        if k > 0.3:
            spirit_ram(c, g, 20, 34 + math.sin(t * 4 * math.pi), t, a=min(1.0, k))
    elif f in xs:
        x = xs[f]
        y = 34 if f < 9 else lerp(34, sy, min(1.0, (f - 8) / 3.0))
        if f >= 12:
            y = sy + (f - 11) * 0.5
        a = 1.0 if f <= 12 else 0.5
        if f in (9, 10):
            speed_lines(c, g, x - 12, y, 1, 0, 1, 1063 + f, count=6, spread=6, length=(8, 14), back=2)
            for gh in (1, 2):                                     # after-images
                spirit_ram(c, g, x - gh * 9, y, t, a=0.35 / gh, gain=0.3)
        spirit_ram(c, g, x, y, t, a=a)
        if f in (7, 8):
            dust_puffs(c, x - 4, 51, f, 7, 4, 1.4, rise=0.4, life=5, seed=1065)
    if 0 <= age <= 4:
        star4(c, g, sx - 4, sy, {0: 11, 1: 8, 2: 5, 3: 3, 4: 2}[age], core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.4)
    sparks(c, g, f, hit, sx - 4, sy, 1067, 14, (1.2, 3.0), 8, (K['violet4'], K['violet3'], K['violet1']), L['violet'], gravity=0.15)
    if f >= 14 and f <= 16:
        sparks(c, g, f, 13, 52, sy, 1069, 10, (0.6, 1.6), 4, (K['violet4'], K['violet3'], K['violet1']), L['violet'], gravity=-0.05)
    motes(c, g, t, 1071, 7, (4, 8, 84, 48), K['violet3'], KG['clay4'], L['violet'], gain=0.4)
    vignette(c, 0.72)
    if f == hit:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Ojo del Huracán
OH_C = (44.0, 30.0)


def ojo_huracan_frame(f):
    """A power: every reaction she provokes draws her a card. A hurricane seen from above turns round a calm eye of
    stars; on a sigil caught in its arms a reaction bursts, and the storm flings a card out to her."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    gradient_bg(c, K['night0'], K['night1'], K['night0'], 0.6)
    cx, cy = OH_C
    dx, dy = c.x - cx, (c.y - cy) * 1.25
    d = np.hypot(dx, dy)
    ang = np.arctan2(dy, dx)
    arms = ((ang / (2 * math.pi) * 3 + np.log(np.maximum(d, 1)) * 1.3 - t * 2) % 1)
    disk = (d > 7) & (d < 40)
    c.put(disk & (arms < 0.5), KG['storm1'])
    c.put(disk & (arms < 0.3), KG['storm2'])
    c.put(disk & (arms < 0.12) & (d < 30), KG['air1'])
    c.put(disk & (arms < 0.05) & (d < 22), KG['air2'])
    g.add(disk & (arms < 0.12) & (d < 30), LG['air'], 0.15)
    eye = d <= 7
    c.put(eye, K['night2'])
    twinkling_stars(c, g, t, 1081, 5, (cx - 5, cy - 4, cx + 5, cy + 4))
    c.put(np.abs(d - 7) <= 0.6, KG['air3'], 0.8)
    g.add(np.abs(d - 7) <= 0.6, LG['air'], 0.4)
    power_ring(c, g, cx, cy, 11, 8.8, t, 0.6, col=KG['air2'], light=LG['air'])
    # a sigil caught in an arm of the storm, going round; the reaction and the flung card
    th = t * 2 * math.pi + 2.2
    sx, sy = cx + math.cos(th) * 24, cy + math.sin(th) * 19
    react = 9
    foe_sigil(c, g, sx, sy, t, hit=(f - react) if react <= f <= react + 4 else -99, r=4.5)
    if f < react - 1:
        elem_pips(c, g, sx - 3, sy - 8, 'water', 1, t, s=0.8)
        if f >= 4:
            elem_pips(c, g, sx + 3, sy - 8, 'air', 1, t, age=f - 4, s=0.8)
    reaction_burst(c, g, sx, sy - 8, f - react + 1, 'water', 'air', size=0.8)
    reaction_sparks(c, g, f, react, sx, sy - 8, 1083)
    a = f - react - 1
    if 0 <= a <= 6:                                                 # the card, flung out along the storm's arm
        u = ease_out(a / 6.0)
        x = lerp(sx, 78, u)
        y = lerp(sy, 52, u) - math.sin(u * math.pi) * 6
        paint_card(c, g, x, y, abs(math.cos(a * 0.9)), glow=0.5)
        if a == 6:
            star4(c, g, x, y - 7, 3, col=K['violet3'], edge=K['violet2'], light=L['violet'])
    motes(c, g, t, 1085, 7, (4, 8, 84, 52), KG['air3'], KG['pink3'], LG['air'], gain=0.35)
    vignette(c, 0.75)
    return c, g


# ---------------------------------------------------------------------------------------- Rayo
RY_SIGIL = (58.0, 40.0)


def rayo_frame(f):
    """11 damage: the storm gathers over the field, the cloud flickers, and a bolt of lightning strikes the sigil."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    strike = 10
    age = f - strike
    flash = {strike: 1.0, strike + 1: 0.6, strike + 2: 0.25}.get(f, 0.15 if f in (4, 7) else 0.0)
    storm_sky(c, g, t, flash, low=40)
    c.put(c.rect(0, 52, AW - 1, AH - 1), K['vio0'])
    sx, sy = RY_SIGIL
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    if f in (4, 7):                                                 # far flickers inside the clouds
        bolt_lightning(c, g, 20 + f * 3, 4, 24 + f * 3, 16, 1091 + f, a=0.5, branches=1)
    if 5 <= f <= 9:
        converge(c, g, f, sx, 8, 5, 5, 1093, 9, 14, (K['cyan4'], K['cyan2']), L['cyan'])
    if 0 <= age <= 2:
        bolt_lightning(c, g, sx - 6, 0, sx, sy, 1095 + age // 2, a=1.0 - age * 0.3, branches=3)
        if age == 0:
            c.put(c.disc(sx, sy, 8), K['cyan3'], 0.6)
            c.put(c.disc(sx, sy, 4), K['white'])
            g.add(c.disc(sx, sy, 10), L['cyan'], 1.4)
    if 0 <= age <= 4:
        star4(c, g, sx, sy, {0: 13, 1: 9, 2: 6, 3: 3, 4: 2}[age], core=K['white'], col=K['cyan4'], edge=K['cyan3'], gain=1.5)
        rr = np.hypot(c.x - sx, (c.y - sy) * 1.3)
        band = np.abs(rr - (5 + age * 4)) <= 0.7
        c.put(band, K['cyan3'], 1 - age / 5)
        g.add(band, L['cyan'], 0.8 * (1 - age / 5))
    falling_sparks(c, g, f, strike, sx, sy, 1097, 14, (1.2, 3.0), 9, (K['white'], K['cyan3'], K['cyan1']), L['cyan'], 52, (0.0, 3.14))
    if strike + 1 <= f <= strike + 10:                               # the scorch smokes
        smoke(c, f, strike + 1, sx, sy + 6, 4, 8, seed=1099, spread=3)
        if f <= strike + 4:
            plus_marks(c, g, sx + 9, sy - 2, f - strike - 1, count=2, col=K['cyan4'], light=L['cyan'])
    vignette(c, 0.72)
    if f == strike:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Remolino
RE_SIGIL = (60.0, 30.0)


def remolino_frame(f):
    """1 Aire, for no mana; Reacción: draw 2. The enemy burns; a little whirl spins round it and leaves a swirl, the air
    meets the fire in a reaction and two cards whirl up out of it."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    windy_heath(c, g, t)
    sx, sy = RE_SIGIL
    react = 9
    foe_sigil(c, g, sx, sy, t, hit=(f - react) if react <= f <= react + 4 else -99, r=6.0)
    if f < react or f >= 22:
        elem_pips(c, g, sx - 4, sy - 12, 'fire', 1, t, a=1.0 if f < react else 0.5)
    if 2 <= f <= 8:                                                 # the whirl spins in round the sigil
        k = (f - 1) / 7.0
        r = 18 * (1 - k) + 7
        for j in range(3):
            th = t * 2 * math.pi * 4 + j * 2.1
            x, y = sx + math.cos(th) * r, sy + math.sin(th) * r * 0.6
            sw = swirl_mask(c, x, y, 2.6, t * 4 + j * 0.3)
            c.put(sw, KG['air3'])
            g.add(sw, LG['air'], 0.6)
        ring = ellipse_ring(c, sx, sy, r, r * 0.6, 0.5) & (((np.arctan2(c.y - sy, c.x - sx) / (2 * math.pi) * 6 + t * 8) % 1) < 0.4)
        c.put(ring, KG['air2'], 0.8)
    if 7 <= f < react:
        elem_pips(c, g, sx + 4, sy - 12, 'air', 1, t, age=f - 7)
    reaction_burst(c, g, sx, sy - 12, f - react + 1, 'fire', 'air')
    reaction_sparks(c, g, f, react, sx, sy - 12, 1101)
    for j, born in enumerate((react + 2, react + 4)):               # two cards spun up
        a = f - born
        if 0 <= a <= 7:
            u = ease_out(a / 7.0)
            th = a * 0.9 + j * math.pi
            x = lerp(sx, 22 + j * 14, u) + math.cos(th) * 4 * (1 - u)
            y = lerp(sy - 12, 18, u) + math.sin(th) * 2 * (1 - u)
            paint_card(c, g, x, y, abs(math.cos(a * 0.8)), glow=0.4, alpha=1.0 if a < 6 else 0.6)
            if a == 6:
                star4(c, g, x, y - 7, 3, col=K['violet3'], edge=K['violet2'], light=L['violet'])
    motes(c, g, t, 1103, 7, (4, 8, 84, 48), KG['air3'], KG['pink3'], LG['air'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Terremoto
TE_SIGILS = ((24.0, 30.0), (46.0, 22.0), (68.0, 30.0))
TE_MANA = (46.0, 58.0)


def terremoto_frame(f):
    """10 damage and 2 Tierra to all; Vacío: Débil 1 to all. She spends all her mana (the void wakes), the ground
    heaves: a shock runs across the canyon, rocks burst up under the three sigils and each keeps two stones; with Vacío
    they sink, weakened."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t)
    paid = 1
    void = 0.0 if f < paid else min(1.0, (f - paid + 1) / 3.0) * (1.0 if f < 21 else 0.4)
    quake = 6
    hits = (8, 9, 10)
    for i, (sx, sy) in enumerate(TE_SIGILS):
        a = f - hits[i]
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=a if 0 <= a <= 4 else -99, r=5.0)
        if a >= 1 and f <= 22:
            elem_pips(c, g, sx, sy - 9, 'earth', 2, t, age=a - 1, spacing=5, s=0.8)
        falling_chevrons(c, g, f, sx, sy + 8, 14 + i, 8, K['steel2'], L['blue'])
        # the rock that bursts up under it
        h = {0: 8, 1: 13, 2: 12, 3: 9, 4: 5}.get(a, 0)
        if h:
            spk = (c.y <= 52) & (c.y >= 52 - h) & (np.abs(c.x - sx) <= 3.5 * np.clip((c.y - (52 - h)) / h, 0, 1) ** 0.8 + 0.5)
            c.put(outline_mask(spk), K['ink'])
            c.put(spk, KG['clay1'])
            c.put(spk & (c.x < sx), KG['clay3'])
            dust_puffs(c, sx, 51, f, hits[i], 5, 1.3, rise=0.4, life=6, seed=1111 + i)
        if a == 0:
            star4(c, g, sx, sy, 6, core=K['white'], col=KG['clay5'], edge=KG['clay3'], light=LG['clay'], gain=1.2)
        falling_sparks(c, g, f, hits[i], sx, sy + 4, 1113 + i, 6, (0.8, 2.0), 7, CLAY_SPARKS, LG['clay'], 52, (0.4, 2.7), gain=0.4)
    if quake <= f <= quake + 6:                                     # the shock running over the ground
        a = f - quake
        for x0 in range(0, AW, 4):
            jump = math.sin((x0 * 0.2 - a * 2.2)) * 1.2 * (1 - a / 7)
            m = c.rect(x0, int(51 + jump), x0 + 3, int(51 + jump))
            c.put(m, KG['clay3'], 0.8)
        crack = c.line(4, 54, 20, 53) | c.line(20, 53, 34, 56) | c.line(34, 56, 52, 53) | c.line(52, 53, 70, 56) | c.line(70, 56, 86, 54)
        c.put(crack, KG['clay4'], 1 - a / 7)
        g.add(crack, LG['clay'], 0.5 * (1 - a / 7))
    mana_row(c, g, TE_MANA[0], TE_MANA[1], 3 if f < paid else 0, total=3, void=void, t=t)
    for i in range(3):
        spend(c, g, f, paid, TE_MANA[0] + (i - 1) * 7, TE_MANA[1], seed=1115 + i)
    motes(c, g, t, 1117, 6, (4, 8, 84, 48), KG['clay4'], K['violet3'], LG['clay'], gain=0.35)
    vignette(c, 0.72)
    if quake <= f <= quake + 5:
        shake(c, g, 1 if f % 2 else -1, 1 if f % 3 == 0 else 0)
    return c, g


from rogue_pool_art_2 import paint_card  # noqa: E402  (used by Ojo del Huracán and Remolino)

ILLUSTRATIONS = {
    'arremetida': arremetida_frame,
    'avivar': avivar_frame,
    'barrera_magica': barrera_magica_frame,
    'capa_hierro': capa_hierro_frame,
    'corriente': corriente_frame,
    'diluvio': diluvio_frame,
    'embestida': embestida_frame,
    'ojo_huracan': ojo_huracan_frame,
    'rayo': rayo_frame,
    'remolino': remolino_frame,
    'terremoto': terremoto_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
