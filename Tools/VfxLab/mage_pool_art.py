"""Animated pixel-art illustrations for the mage's loot cards, first batch: the 12 commons (88x64, 24 frames at 12 fps,
seamless loop), and the mage's shared vocabulary for the rest of her loot (mage_pool_art_2.py ..).

Same technique as the rest of the card art (docs/art-style.md): no figure, each picture is the spell. One picture per
mechanic on every mage card:
  element on an enemy  = its glyph over the enemy's sigil, one per stack (fire = a flame, water = a drop, earth = a
                         faceted stone, air = a swirl), in the game's element inks (glossary FIRE_INK ...)
  reaction             = two glyphs of different elements on one sigil are drawn into each other and burst in the
                         game's reaction pink (REACTION_INK), then the reaction's own effect
  Vacío (0 mana left)  = the row of her mana crystals drains to empty and a violet void ring wakes round it
  block / draw / mana  = the blue diamond ward, a card flipping up, the blue mana crystal (as on every card)
  all enemies          = three sigils
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode, shift
from rogue_art import (AW, AH, FRAMES, K, L, ease_out, ease_in_out, frac, gradient_bg, vignette, star4, motes,
                       outline_mask, crescent)
from mage_art import KM, LM, twinkling_stars, sparks, ellipse_ring, flame, flame_labels, paint_flame
from warrior_art import shake, dust_puffs, falling_sparks
from rogue_pool_art import mana_drop, speed_lines, converge, diamond_ring
from rogue_pool_art_2 import paint_card
from rogue_pool_art_3 import plus_marks, rising_card, ward_rings as _ward_rings
from rogue_pool_art_4 import draw_pile, comet
from rogue_pool_art_5 import power_ring
from warrior_pool_art import KP, LP, foe_sigil, sage, contact_shadow, floor_slabs

KG = dict(KP)
KG.update({k: v for k, v in KM.items() if k.startswith(('fire', 'smoke'))})
KG.update({
    # the game's element inks as 5-step ramps: water (110, 176, 255), earth (214, 168, 100), air (170, 236, 240)
    'aqua0': hexc('#0c1f4a'), 'aqua1': hexc('#1d4f9e'), 'aqua2': hexc('#3d86e0'), 'aqua3': hexc('#6eb0ff'), 'aqua4': hexc('#d4ecff'),
    'clay0': hexc('#2a1c10'), 'clay1': hexc('#4f3820'), 'clay2': hexc('#7c5c34'), 'clay3': hexc('#b08850'),
    'clay4': hexc('#d6a864'), 'clay5': hexc('#f2dcae'),
    'air0': hexc('#1c3a44'), 'air1': hexc('#3e7a86'), 'air2': hexc('#7cc4cc'), 'air3': hexc('#aaecf0'), 'air4': hexc('#e8fdff'),
    # reactions: REACTION_INK (255, 150, 220)
    'pink0': hexc('#4a1236'), 'pink1': hexc('#9a2a6e'), 'pink2': hexc('#e05aa8'), 'pink3': hexc('#ff96dc'), 'pink4': hexc('#ffe0f4'),
    # the void of Vacío
    'void0': hexc('#05030a'), 'void1': hexc('#1a0a2e'), 'void2': hexc('#3b1866'),
    # scenery
    'rock0': hexc('#120e16'), 'rock1': hexc('#1f1924'), 'rock2': hexc('#2e2534'), 'rock3': hexc('#443848'),
    'lava0': hexc('#3a0c0a'), 'lava1': hexc('#7a1e10'), 'lava2': hexc('#c2441a'),
    'sea0': hexc('#060d1e'), 'sea1': hexc('#0b1a36'), 'sea2': hexc('#132a50'), 'sea3': hexc('#21467a'),
    'grass0': hexc('#0b1410'), 'grass1': hexc('#142418'), 'grass2': hexc('#203a24'), 'grass3': hexc('#2f5432'),
    'shelf0': hexc('#120a0c'), 'shelf1': hexc('#24140f'), 'shelf2': hexc('#3a2216'),
    'book0': hexc('#3a1426'), 'book1': hexc('#1c2a4a'), 'book2': hexc('#2a3a1c'), 'book3': hexc('#4a3414'),
})
LG = dict(LP)
LG.update({
    'fire': LM['fire'], 'ember': LM['ember'],
    'aqua': np.array([0.35, 0.62, 1.0, 1]), 'clay': np.array([0.85, 0.62, 0.3, 1]), 'air': np.array([0.62, 0.95, 1.0, 1]),
    'pink': np.array([1.0, 0.45, 0.82, 1]), 'void': np.array([0.45, 0.2, 0.85, 1]),
})
# per element: (outline, dark, mid, light, bright), its light
ELEM = {
    'fire': ((KG['fire0'], KG['fire1'], KG['fire2'], KG['fire3'], KG['fire4']), LG['fire']),
    'water': ((KG['aqua0'], KG['aqua1'], KG['aqua2'], KG['aqua3'], KG['aqua4']), LG['aqua']),
    'earth': ((KG['clay0'], KG['clay1'], KG['clay2'], KG['clay4'], KG['clay5']), LG['clay']),
    'air': ((KG['air0'], KG['air1'], KG['air2'], KG['air3'], KG['air4']), LG['air']),
}
PINK = (KG['pink4'], KG['pink3'], KG['pink1'])
FIRE_SPARKS = (KG['fire5'], KG['fire3'], KG['fire1'])
AQUA_SPARKS = (KG['aqua4'], KG['aqua3'], KG['aqua1'])
CLAY_SPARKS = (KG['clay5'], KG['clay3'], KG['clay1'])
AIR_SPARKS = (KG['air4'], KG['air3'], KG['air1'])


def ward_rings(c, g, x, y, a, size=12, squash=1.0, life=7):
    """The blue diamond ward (rogue_pool_art_3.ward_rings), only while it lives (a in 0..life)."""
    if 0 <= a <= life:
        _ward_rings(c, g, x, y, a, size=size, squash=squash, life=life)


def lerp(a, b, u):
    return a + (b - a) * u


# ---------------------------------------------------------------------------------------- the elements
def tear_mask(c, x, y, r, tip=2.2, lean=0.0):
    """A drop or flame: round bottom of radius r at (x, y), its point tip*r above, leaning sideways by `lean` px."""
    dy = c.y - y
    up = np.clip(-dy / (tip * r), 0, 1)
    dx = c.x - (x + lean * up ** 1.5)
    body = dx * dx + dy * dy <= r * r
    cone = (dy <= 0) & (dy >= -tip * r) & (np.abs(dx) <= r * (1 - up) ** 0.9)
    return body | cone


def stone_mask(c, x, y, rx, ry, cut=0.75):
    """A faceted stone: a box with its corners cut off (an octagon)."""
    dx, dy = np.abs(c.x - x), np.abs(c.y - y)
    return (dx <= rx) & (dy <= ry) & (dx / rx + dy / ry <= 1 + cut)


def swirl_mask(c, x, y, r, t=0.0, w=0.62):
    """A swirl of wind: an arc winding inwards, turning with t."""
    dx, dy = c.x - x, c.y - y
    d = np.hypot(dx, dy)
    ang = (np.arctan2(dy, dx) / (2 * math.pi) - t) % 1.0
    rr = r * (1 - 0.55 * ang)
    return (ang < 0.82) & (np.abs(d - rr) <= w)


def elem_glyph(c, g, x, y, kind, s=1.0, a=1.0, gain=1.0, t=0.0):
    """One stack of an element as a small glyph centred at (x, y)."""
    (o, d, m_, l_, b), light = ELEM[kind]
    if kind == 'fire':
        lean = 0.7 * math.sin((t * 4 + x * 0.13) * 2 * math.pi)
        m = tear_mask(c, x, y + 1.2 * s, 2.0 * s, 1.8, lean)
        core = tear_mask(c, x + lean * 0.2, y + 1.9 * s, 1.0 * s, 1.4, lean * 0.5)
        c.put(outline_mask(m), K['ink'], a)
        c.put(m, d, a)
        c.put(m & (c.y < y + 1.8 * s), m_, a)
        c.put(core, l_, a)
        c.put(core & (c.y > y + 1.4 * s), b, a)
        g.add(m, light, 0.7 * gain * a)
        g.add(core, LG['ember'], 0.6 * gain * a)
    elif kind == 'water':
        m = tear_mask(c, x, y + 1.3 * s, 2.0 * s, 1.6)
        c.put(outline_mask(m), K['ink'], a)
        c.put(m, d, a)
        c.put(m & (c.x - x + (c.y - y - 1.3 * s) * 0.4 < 0.6), m_, a)
        c.put(m & (c.x - x + (c.y - y - 1.3 * s) * 0.4 < -0.8), l_, a)
        c.put(c.pixel(x - 0.8 * s, y + 0.6 * s), b, a)
        g.add(m, light, 0.6 * gain * a)
    elif kind == 'earth':
        m = stone_mask(c, x, y, 2.6 * s, 2.3 * s)
        c.put(outline_mask(m), K['ink'], a)
        c.put(m, d, a)
        c.put(m & (c.x - x + (c.y - y) < 0.5), m_, a)
        c.put(m & (c.x - x + (c.y - y) < -1.5), l_, a)
        c.put(m & (c.x - x > 1.2) & (c.y - y > 0.5), o, a)
        c.put(c.pixel(x - 1.2 * s, y - 1.1 * s), b, a)
        g.add(m, light, 0.3 * gain * a)
    else:
        m = swirl_mask(c, x, y, 2.8 * s, t)
        m2 = c.pixel(x, y)
        c.put(dilate(m | m2) & ~(m | m2), K['ink'], a * 0.7)
        c.put(m, m_, a)
        c.put(m & (c.y < y), l_, a)
        c.put(m2, b, a)
        g.add(m | m2, light, 0.6 * gain * a)


def elem_pips(c, g, x, y, kind, n, t, age=99, a=1.0, spacing=6.0, s=1.0, gain=1.0):
    """n stacks of an element over an enemy, centred at (x, y); with `age` they pop in one per frame (a little star on
    the frame each appears)."""
    for i in range(n):
        ai = age - i
        if ai < 0:
            continue
        px = x + (i - (n - 1) / 2) * spacing
        pop = 1.35 if ai == 0 else 1.0
        elem_glyph(c, g, px, y, kind, s * pop, a, gain * (1.6 if ai == 0 else 1.0), t + i * 0.17)
        if ai == 0:
            (_, _, _, l_, b), light = ELEM[kind]
            star4(c, g, px, y - 4, 2, core=K['white'], col=b, edge=l_, light=light, gain=0.8)


def elem_orb(c, g, x, y, kind, r, t, gain=1.0):
    """An elemental orb in flight: the element's ramp in a ball, white core."""
    (o, d, m_, l_, b), light = ELEM[kind]
    dd = np.hypot(c.x - x, c.y - y) / max(r, 0.3)
    body = dd <= 1.0
    c.put(outline_mask(body), o)
    c.put(body, d)
    c.put(body & (dd <= 0.85) & ((c.x - x) + (c.y - y) < r * 0.4), m_)
    c.put(body & (dd <= 0.55), l_)
    c.put(body & (dd <= 0.28), b)
    g.add(c.disc(x, y, r * 1.4), light, gain * 0.35)
    g.add(body, light, gain * 0.6)


def reaction_burst(c, g, x, y, age, ka, kb, size=1.0, gain=1.0):
    """A reaction: the two element glyphs are drawn into each other (age 0), burst in reaction pink (1..) with a ring,
    a star and sparks. Returns True on the burst frame."""
    if age == 0:
        for k, kind in ((0, ka), (1, kb)):
            ang = math.pi * k + 0.6
            elem_glyph(c, g, x + math.cos(ang) * 4 * size, y + math.sin(ang) * 3 * size, kind, size * 0.9, gain=1.4)
        m = c.disc(x, y, 2.5 * size)
        c.put(m, KG['pink3'])
        g.add(c.disc(x, y, 5 * size), LG['pink'], 0.5 * gain)
        return False
    if age < 1 or age > 8:
        return False
    if age == 1:
        c.put(c.disc(x, y, 7 * size), KG['pink2'], 0.7)
        c.put(c.disc(x, y, 4.5 * size), KG['pink3'])
        c.put(c.disc(x, y, 2.2 * size), K['white'])
        g.add(c.disc(x, y, 8 * size), LG['pink'], 1.4 * gain)
    if age <= 4:
        star4(c, g, x, y, int({1: 11, 2: 8, 3: 5, 4: 2}[age] * size), core=K['white'], col=KG['pink4'], edge=KG['pink3'],
              light=LG['pink'], gain=1.4 * gain)
    rad = (3 + 6 * ease_out((age - 1) / 7.0) + age * 0.6) * size
    k = 1 - (age - 1) / 8.0
    rr = np.hypot(c.x - x, (c.y - y) * 1.2)
    band = np.abs(rr - rad) <= 0.7
    c.put(band, KG['pink3'], k)
    c.put(np.abs(rr - (rad - 1.8)) <= 0.5, KG['pink1'], k * 0.7)
    g.add(band, LG['pink'], 0.9 * k * gain)
    return age == 1


def reaction_sparks(c, g, f, born, x, y, seed, gain=1.0):
    sparks(c, g, f, born, x, y, seed, 12, (1.2, 2.8), 7, PINK, LG['pink'], gravity=0.12, gain=gain)


def mana_row(c, g, x, y, full, total=1, void=0.0, t=0.0, spacing=7.0):
    """Her mana crystals at the bottom of the picture: full ones lit, spent ones dark outlines; void > 0 wakes the violet
    void ring of Vacío round the row (she has 0 mana left)."""
    if void > 0.02:
        rx, ry = total * spacing * 0.5 + 4.5, 6.5
        ring = ellipse_ring(c, x, y, rx, ry, 0.55)
        ang = np.arctan2((c.y - y) / ry, (c.x - x) / rx)
        dash = ((ang / (2 * math.pi) * 8 - t * 2) % 1) < 0.6
        c.put(c.disc(x, y, rx) & (np.abs(c.y - y) < ry), KG['void0'], 0.5 * void)
        c.put(ring, KG['void2'], void)
        c.put(ring & dash, K['violet2'], void)
        g.add(ring & dash, LG['void'], 0.8 * void)
        inner = ellipse_ring(c, x, y, rx * 0.7, ry * 0.6, 0.45) & ~dash
        c.put(inner, KG['void1'], void)
    for i in range(total):
        px = x + (i - (total - 1) / 2) * spacing
        if i < full:
            mana_drop(c, g, px, y)
        else:
            dx, dy = c.x - px, c.y - y
            m = np.abs(dx) / 2.6 + np.abs(dy) / 4.2 <= 1.0
            c.put(outline_mask(m), K['ink'])
            c.put(m, KG['void1'] if void > 0.3 else KG['mana0'])
            c.put(m & ~erode(m), K['violet1'] if void > 0.3 else KG['mana1'], 0.8)
            if void > 0.3:
                g.add(m & ~erode(m), LG['void'], 0.3 * void)


def spend(c, g, f, born, x, y, seed=0):
    """The crystal she pays with breaks into blue motes that rise (the card's cost)."""
    sparks(c, g, f, born, x, y, seed, 7, (0.4, 1.0), 5, (KG['mana3'], KG['mana2'], KG['mana1']), LG['mana'],
           gravity=-0.08, gain=0.8)
    if f == born:
        star4(c, g, x, y, 3, core=K['white'], col=KG['mana3'], edge=KG['mana2'], light=LG['mana'])


def smoke(c, f, born, x, y, count=4, life=8, seed=0, spread=2.0, rise=1.4, big=1.0, cols=None):
    """Puffs of smoke that rise, grow and thin out."""
    age = f - born
    if not 0 <= age <= life:
        return
    lo, hi = cols or (KG['smoke1'], KG['smoke2'])
    rng = np.random.default_rng(seed)
    k = 1 - age / (life + 1)
    for i in range(count):
        d = rng.uniform(0, 2)
        a = age - d
        if a < 0:
            continue
        px = x + rng.uniform(-spread, spread) + a * rng.uniform(-0.4, 0.4)
        py = y - a * rise * rng.uniform(0.7, 1.2)
        r = (1.0 + a * 0.5) * big
        m = c.disc(px, py, r)
        c.put(m, lo, 0.8 * k)
        c.put(m & c.disc(px - 0.6, py - 0.6, r * 0.7), hi, k)


def fire_burst(c, g, x, y, age, r=9.0, seed=0):
    """A ball of fire bursting at (x, y): it swells, its core cools from white to red and smoke takes over."""
    if not 0 <= age <= 6:
        return
    if age == 0:
        c.put(c.disc(x, y, r), KG['fire3'], 0.7)
        c.put(c.disc(x, y, r * 0.6), KG['fire5'])
        g.add(c.disc(x, y, r * 1.2), LG['fire'], 1.4)
        return
    R = r * (0.75 + 0.45 * ease_out(min(1.0, age / 3)))
    ang = np.arctan2(c.y - y, c.x - x)
    lobes = 1 + 0.2 * np.sin(ang * 5 + seed) + 0.1 * np.sin(ang * 9 - age + seed * 2)
    d = np.hypot(c.x - x, (c.y - y) * 1.1) / (R * lobes)
    cool = age / 6.0
    lab = np.zeros((c.h, c.w), int)
    lab[d <= 1.0] = 2
    lab[d <= 0.8 - 0.3 * cool] = 3
    lab[d <= 0.55 - 0.35 * cool] = 4
    lab[d <= 0.3 - 0.3 * cool] = 5
    if age >= 4:                                   # it thins out from the middle
        lab[(d <= 0.5 * cool) & (lab > 0)] = 0
    lab[(lab == 0) & dilate(lab > 0) & (d <= 1.15)] = 1
    paint_flame(c, g, lab, gain=1.2 * (1 - cool * 0.6))


def bolt_lightning(c, g, x0, y0, x1, y1, seed, a=1.0, width=1, pal=None, light=None, branches=2):
    """A jagged bolt of lightning from (x0, y0) to (x1, y1), white core and a coloured glow, with short branches."""
    pal = pal or (K['violet2'], K['cyan3'], K['white'])
    light = L['cyan'] if light is None else light
    rng = np.random.default_rng(seed)
    pts = [(x0, y0)]
    n = 7
    for i in range(1, n):
        u = i / n
        pts.append((lerp(x0, x1, u) + rng.uniform(-4, 4), lerp(y0, y1, u) + rng.uniform(-1.5, 1.5)))
    pts.append((x1, y1))
    m = np.zeros((c.h, c.w), bool)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        m |= c.line(ax, ay, bx, by)
    for j in range(branches):
        k = int(rng.integers(2, n - 1))
        ax, ay = pts[k]
        ex, ey = ax + rng.uniform(-8, 8), ay + rng.uniform(3, 8)
        mid = (lerp(ax, ex, 0.5) + rng.uniform(-2, 2), lerp(ay, ey, 0.5))
        m |= c.line(ax, ay, *mid) | c.line(*mid, ex, ey)
    core = m
    glow_m = dilate(m, True) if width else m
    c.put(glow_m & ~core, pal[0], a)
    c.put(core, pal[1], a)
    c.put(core & c.disc(x1, y1, 12), pal[2], a)
    g.add(glow_m, light, 1.0 * a)
    g.add(core, L['white'], 0.6 * a)
    return m


# ---------------------------------------------------------------------------------------- scenes
def wizard_tower(c, g, t, window=(18, 20), tone=None):
    """Inside her tower: stone walls, an arched window on the stars, a bookcase, a flagstone floor."""
    gradient_bg(c, KG['rock1'], KG['rock2'], KG['rock1'], 0.6)
    for y in range(4, 50, 6):                                       # courses of stone
        c.put(c.rect(0, y, AW - 1, y), KG['rock0'], 0.8)
        for x in range((y * 7) % 11, AW, 11):
            c.put(c.rect(x, y + 1, x, y + 5), KG['rock0'], 0.6)
    wx, wy = window
    win = (np.abs(c.x - wx) <= 6) & (c.y >= wy - 4) & (c.y <= wy + 12) | c.disc(wx, wy - 4, 6)
    c.put(dilate(win) & ~win, KG['rock3'])
    c.put(win, K['night1'])
    c.put(win & (c.y > wy + 4), K['night2'])
    c.put(win & (np.abs(c.x - wx) < 0.6), KG['rock0'])
    twinkling_stars(c, g, t, 701 + wx, 5, (wx - 5, wy - 9, wx + 5, wy + 10))
    c.put(c.rect(wx - 7, wy + 13, wx + 7, wy + 14), KG['rock3'])
    # a bookcase on the right wall
    bx0, bx1 = 56, 86
    c.put(c.rect(bx0, 14, bx1, 49), KG['shelf1'])
    c.put(c.rect(bx0, 14, bx1, 15), KG['shelf2'])
    for i, y in enumerate((17, 26, 35, 44)):
        c.put(c.rect(bx0, y + 6, bx1, y + 7), KG['shelf2'])
        x = bx0 + 2
        j = i * 3
        while x < bx1 - 2:
            w = 2 + (j * 7) % 3
            h = 4 + (j * 5) % 3
            col = (KG['book0'], KG['book1'], KG['book2'], KG['book3'])[j % 4]
            c.put(c.rect(x, y + 6 - h, x + w - 1, y + 5), col)
            c.put(c.rect(x, y + 6 - h, x, y + 5), KG['shelf2'], 0.5)
            x += w + (1 if j % 5 == 0 else 0)
            j += 1
    floor_slabs(c, 50, (KG['rock0'], KG['rock1'], KG['rock2'], KG['rock3']))


def night_badlands(c, g, t, lava=0.0, moon=True):
    """A canyon at night: mesas on the stars, a rocky floor; `lava` lights cracks far off."""
    gradient_bg(c, K['night0'], K['night2'], KG['lava0'] if lava > 0 else K['vio1'], 0.6)
    if moon:
        mx, my = 70.0, 11.0
        m = c.disc(mx, my, 4.5) & ~c.disc(mx + 2.4, my - 1.4, 3.9)      # a thin crescent moon
        c.put(m, K['moon1'])
        c.put(m & (c.x < mx - 2.4), K['moon2'])
        g.add(m, L['blue'], 0.2)
    twinkling_stars(c, g, t, 711, 14, (2, 2, 86, 26), avoid=(70, 11, 8))
    mesa = c.poly([(0, 40), (6, 40), (8, 30), (20, 30), (22, 38), (34, 39), (38, 33), (46, 33), (48, 40), (60, 41),
                   (64, 35), (78, 35), (80, 41), (88, 41), (88, 64), (0, 64)])
    c.put(mesa, KG['rock1'])
    c.put(mesa & ~shift(mesa, 0, 1), KG['rock3'])
    c.put(mesa & (c.y > 41), KG['rock0'], 0.6)
    if lava > 0:
        for x0, w in ((14, 6), (52, 8)):
            gl = (np.abs(c.x - x0) <= w) & (np.abs(c.y - 43) <= 0.5)
            c.put(gl, KG['lava2'], lava)
            g.add(gl, LG['fire'], 0.3 * lava)
    ground = c.rect(0, 50, AW - 1, AH - 1)
    c.put(ground, KG['rock1'])
    c.put(c.rect(0, 50, AW - 1, 50), KG['rock3'])
    for x in (5, 19, 33, 47, 61, 75):
        c.put(c.rect(x, 53 + x % 4, x + 3, 53 + x % 4), KG['rock0'])
        c.put(c.rect(x + 1, 52 + x % 4, x + 2, 52 + x % 4), KG['rock2'])


def sea_cliff(c, g, t, moon=(16, 12)):
    """The sea at night from a cliff: a moon and its road on the water, waves rolling in."""
    gradient_bg(c, K['night0'], K['night1'], KG['sea1'], 0.5)
    mx, my = moon
    c.put(c.disc(mx, my, 9), K['night3'], 0.25)
    m = c.disc(mx, my, 5)
    c.put(m, K['moon1'])
    c.put(m & (c.x + c.y < mx + my - 1), K['moon2'])
    g.add(m, L['blue'], 0.2)
    twinkling_stars(c, g, t, 721, 12, (2, 2, 86, 28), avoid=(mx, my, 9))
    sea = c.y >= 34
    c.put(sea, KG['sea1'])
    for i in range(6):
        y = 36 + i * 4.5
        off = (t * (i % 2 * 2 - 1) * 2 * 11 + i * 5) % 11
        crest = (np.abs(c.y - y) <= 0.5) & (((c.x + off) % 11) < 6)
        c.put(crest, KG['sea3'], 0.8)
    road = sea & (np.abs(c.x - mx) <= 2 + (c.y - 34) * 0.25) & ((np.floor(c.y) % 3) == 0)
    c.put(road, K['moon0'], 0.8)
    g.add(road, L['blue'], 0.1)
    c.put(c.rect(0, 34, AW - 1, 34), KG['sea2'])


def windy_heath(c, g, t, tone=0):
    """A hilltop heath at dusk: clouds racing, tall grass bending in the wind."""
    gradient_bg(c, K['night1'], KG['air0'] if tone else K['night2'], K['vio2'], 0.55)
    for i, (y, w, sp) in enumerate(((10, 18, 1), (17, 24, 2), (24, 14, 1))):
        off = (t * sp * AW) % (AW + w)
        cx = -w / 2 + off
        cl = (np.abs(c.y - y) <= 1.5) & (np.abs(c.x - cx) <= w / 2) | (np.abs(c.y - y + 1.5) <= 1) & (np.abs(c.x - cx - 2) <= w / 3)
        c.put(cl, KG['air0'] if i % 2 else K['night3'], 0.7)
        c.put(cl & ~shift(cl, 0, 1), KG['air1'], 0.5)
    twinkling_stars(c, g, t, 731, 8, (2, 2, 86, 20))
    hill = c.poly([(0, 46), (18, 41), (40, 43), (62, 40), (88, 44), (88, 64), (0, 64)])
    c.put(hill, KG['grass1'])
    c.put(hill & ~shift(hill, 0, 1), KG['grass3'])
    for x in range(1, AW, 3):
        h = 4 + (x * 7) % 4
        bend = 1.5 + math.sin((t * 2 + x * 0.05) * 2 * math.pi) * 1.0
        base = 47 + (x * 3) % 5
        blade = c.line(x, base, x + bend, base - h)
        c.put(blade, KG['grass2'] if x % 2 else KG['grass3'])
    c.put(c.rect(0, 54, AW - 1, AH - 1), KG['grass0'])


def drip_cave(c, g, t):
    """A cave with stalactites, a pool on the floor catching the light of glowing moss."""
    gradient_bg(c, KG['rock0'], KG['rock1'], KG['rock0'], 0.6)
    top = np.zeros((c.h, c.w), bool)
    for x0, w, h in ((4, 5, 10), (14, 3, 6), (24, 4, 9), (36, 3, 5), (50, 3, 7), (77, 5, 11), (86, 4, 6)):
        top |= (c.y <= h * np.clip(1 - np.abs(c.x - x0) / w, 0, 1) ** 0.6 + 2) & (np.abs(c.x - x0) <= w)
    top |= c.y <= 2
    c.put(top, KG['rock2'])
    c.put(top & ~shift(top, -1, 0), KG['rock3'], 0.7)
    for x in (10, 30, 47, 73):                                        # glowing moss on the walls
        m = c.disc(x, 46 + x % 5, 1.6)
        c.put(m, KP['heal1'], 0.7)
        g.add(m, LP['heal'], 0.15)
    floor = c.poly([(0, 50), (20, 48), (44, 51), (70, 49), (88, 51), (88, 64), (0, 64)])
    c.put(floor, KG['rock1'])
    c.put(floor & ~shift(floor, 0, 1), KG['rock3'])
    pool = c.disc(44, 56, 14) & (np.abs(c.y - 56) <= 2.5)
    c.put(pool, KG['sea1'])
    c.put(pool & (np.abs(c.y - 55) <= 0.5) & ((np.floor(c.x + t * 22) % 7) < 3), KG['aqua2'], 0.7)
    g.add(pool, LG['aqua'], 0.05)


def arcane_hall(c, g, t, rune=1.0):
    """A dark sanctum: two pillars, an arch, a rune circle on the floor."""
    gradient_bg(c, K['vio0'], K['vio1'], K['vio0'], 0.6)
    arch = c.disc(44, 30, 30) & (c.y <= 50) & ~c.disc(44, 30, 24)
    c.put(arch, K['vio2'])
    c.put(arch & ~shift(arch, 0, 1), K['vio3'])
    for x in (12, 76):
        p = (np.abs(c.x - x) <= 4) & (c.y >= 8) & (c.y <= 50)
        c.put(p, K['vio2'])
        c.put(p & (c.x < x - 1), K['vio3'])
        c.put(p & (c.x > x + 2), K['vio1'])
        c.put((np.abs(c.x - x) <= 5) & ((np.abs(c.y - 9) <= 1) | (np.abs(c.y - 49) <= 1)), K['vio3'])
    twinkling_stars(c, g, t, 741, 6, (24, 8, 64, 30), light=L['violet'])
    floor_slabs(c, 51, (K['vio0'], K['vio1'], K['vio2'], K['vio3']))
    if rune > 0:
        power_ring(c, g, 44, 56, 20, 3.4, t, 0.55 * rune)


# ---------------------------------------------------------------------------------------- Bola de Fuego
BF_HOME = (16.0, 44.0)
BF_SIGIL = (67.0, 28.0)


def bola_fuego_frame(f):
    """8 damage and 3 Fuego: a fireball swells over her brazier, flies in an arc and bursts on the sigil, which keeps
    three flames."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, lava=0.7)
    hx, hy = BF_HOME
    sx, sy = BF_SIGIL
    hit = 11
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=7.0)
    # the brazier: an iron bowl on three legs
    bowl = c.disc(hx, hy + 6, 6) & (c.y >= hy + 6) & (c.y <= hy + 9)
    legs = c.line(hx - 4, hy + 9, hx - 6, hy + 13) | c.line(hx + 4, hy + 9, hx + 6, hy + 13) | c.line(hx, hy + 9, hx, hy + 13)
    c.put(outline_mask(bowl | legs), K['ink'])
    c.put(bowl | legs, KP['iron1'])
    c.put(bowl & (c.y < hy + 7.5), KP['iron2'])
    c.put(c.rect(int(hx) - 5, int(hy) + 6, int(hx) + 5, int(hy) + 6), KG['fire2'])
    g.add(c.rect(int(hx) - 5, int(hy) + 6, int(hx) + 5, int(hy) + 6), LG['fire'], 0.5)
    flame(c, g, hx, hy + 5, 4.5, 3.0, t, 0.3, sway_amp=0.8, side=False)
    # the ball: grows over the brazier (0-7), pulls down (8), flies (9-10), bursts (11); a new one gathers from 15
    if f <= 8 or f >= 16:
        k = (f + 1) / 9.0 if f <= 8 else (f - 15) / 9.0 * 0.85
        r = 1.5 + 4.0 * ease_out(min(1.0, k))
        by = hy - 6 - r + (1.5 if f == 8 else 0)
        converge(c, g, f, hx, by, 4, 5, 751, 8, 11, (KG['fire4'], KG['fire2']), LG['fire'])
        fire_ball(c, g, hx, by, r, t)
    elif 9 <= f <= 10:
        u = {9: 0.42, 10: 0.8}[f]
        x = lerp(hx, sx, u)
        y = lerp(hy - 12, sy, u) - math.sin(u * math.pi) * 14
        pu = u - 0.2
        px_, py_ = lerp(hx, sx, pu), lerp(hy - 12, sy, pu) - math.sin(pu * math.pi) * 14
        comet(c, g, x, y, px_, py_, (KG['fire1'], KG['fire3'], KG['fire5']), LG['fire'], r=3.2, gain=1.2)
        fire_ball(c, g, x, y, 4.5, t)
        sparks(c, g, f, f - 1, px_, py_, 753 + f, 6, (0.3, 0.8), 4, FIRE_SPARKS, LG['ember'], gravity=0.1)
        smoke(c, f, f, px_, py_, 2, 4, seed=755 + f, spread=1.0, rise=0.6)
    fire_burst(c, g, sx, sy, age, r=10.0, seed=3)
    smoke(c, f, hit + 3, sx, sy - 4, 5, 7, seed=757, spread=4.0)
    sparks(c, g, f, hit, sx, sy, 759, 14, (1.2, 3.0), 8, FIRE_SPARKS, LG['ember'], gravity=0.18)
    # three flames stay on the sigil until the loop closes
    if 13 <= f <= 23:
        elem_pips(c, g, sx, sy - 13, 'fire', 3, t, age=f - 13, a=1.0 if f < 22 else 0.6)
    motes(c, g, t, 761, 8, (4, 8, 84, 48), KG['fire4'], KG['fire2'], LG['ember'], gain=0.45)
    vignette(c, 0.72)
    if f == hit:
        shake(c, g, 1, 0)
    return c, g


def fire_ball(c, g, x, y, r, t, gain=1.0):
    """A round ball of fire with licking edges."""
    if r <= 0.5:
        return
    ang = np.arctan2(c.y - y, c.x - x)
    lobes = 1 + 0.14 * np.sin(ang * 6 + t * 12 * math.pi) + 0.08 * np.sin(ang * 11 - t * 20 * math.pi)
    d = np.hypot(c.x - x, c.y - y) / (r * lobes)
    lab = np.zeros((c.h, c.w), int)
    lab[d <= 1.0] = 2
    lab[d <= 0.78] = 3
    lab[d <= 0.55] = 4
    lab[d <= 0.3] = 5
    lab[(lab == 0) & dilate(lab > 0)] = 1
    paint_flame(c, g, lab, gain)


# ---------------------------------------------------------------------------------------- Brisa
BR_SIGILS = ((60.0, 18.0), (74.0, 30.0), (60.0, 42.0))


def brisa_frame(f):
    """Air 1 to all enemies and draw 1: a breeze crosses the heath and leaves a swirl on each sigil, then lifts a card."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    windy_heath(c, g, t, tone=1)
    hits = (8, 10, 12)
    for i, (sx, sy) in enumerate(BR_SIGILS):
        a = f - hits[i]
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=a if 0 <= a <= 3 else -99, r=5.0)
        if a >= 0 and f <= 22:
            elem_pips(c, g, sx, sy - 9, 'air', 1, t, age=a)
    # the gust: streaks of wind sweeping from the left across the three sigils
    if 4 <= f <= 15:
        u = (f - 4) / 11.0
        for j in range(5):
            y0 = 14 + j * 7
            head = -6 + u * 104 - j * 4
            m = np.zeros((c.h, c.w), bool)
            for s in range(18):
                x = head - s
                y = y0 + math.sin((x * 0.09 + j) ) * 2.5
                m |= c.pixel(x, y)
            m &= (c.x >= 0)
            k = 0.9
            c.put(m, KG['air3'] if j % 2 else KG['air2'], k)
            g.add(m, LG['air'], 0.5)
            lx, ly = head - 2, y0 + math.sin((head * 0.09 + j)) * 2.5   # a leaf riding the gust
            if j in (1, 3):
                leaf = c.disc(lx, ly, 1.2) | c.pixel(lx + 1.5, ly + 0.5)
                c.put(leaf, KP['leaf2'])
                c.put(c.pixel(lx - 0.5, ly - 0.5), KP['leaf3'])
    # the card it lifts: up from the grass on the wind (draw 1)
    rising_card(c, g, f, 14, 20, 52, 18, life=8, seed=1)
    if 13 <= f <= 20:
        sw = swirl_mask(c, 20, 52 - (f - 13) * 4, 5, t * 2) 
        c.put(sw, KG['air2'], 0.6)
        g.add(sw, LG['air'], 0.4)
    motes(c, g, t, 771, 8, (4, 8, 84, 48), KG['air3'], KG['air2'], LG['air'], gain=0.45)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Chispa
CH_SIGIL = (66.0, 30.0)


def chispa_frame(f):
    """3 damage and draw 1: an arcane spark flits about her study like a firefly, darts at the sigil and a card flips
    up out of the crackle."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    wizard_tower(c, g, t)
    sx, sy = CH_SIGIL
    hit = 10
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)

    def path(ff):                                   # the spark's flight: a looping flit, then a dart
        if ff <= 7:
            u = ff / 8.0
            return 22 + 10 * math.sin(u * 2 * math.pi * 1.5), 30 + 7 * math.sin(u * 2 * math.pi * 2 + 0.5)
        if ff <= 10:
            k = ease_in_out((ff - 7) / 3.0)
            x0, y0 = path(7)
            return lerp(x0, sx, k), lerp(y0, sy, k) - math.sin(k * math.pi) * 4
        u = (ff - 14) / 10.0
        return lerp(sx, 22, ease_out(u)), lerp(sy, 30, ease_out(u)) - math.sin(u * math.pi) * 10

    if f <= 10 or f >= 15:
        x, y = path(f)
        px_, py_ = path(f - 1) if f > 0 else path(23)
        comet(c, g, x, y, px_, py_, (K['violet1'], K['violet3'], K['white']), L['violet'], r=1.6, gain=1.0)
        star4(c, g, x, y, 3 if f % 2 else 2, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'])
    if 0 <= age <= 3:
        bolt_lightning(c, g, sx - 9, sy - 6, sx, sy, 781 + f, a=1 - age / 4, pal=(K['violet1'], K['violet3'], K['white']), light=L['violet'], branches=1)
        bolt_lightning(c, g, sx + 8, sy - 7, sx, sy, 783 + f, a=1 - age / 4, pal=(K['violet1'], K['violet3'], K['white']), light=L['violet'], branches=1)
        star4(c, g, sx, sy, {0: 9, 1: 6, 2: 4, 3: 2}[age], core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
    sparks(c, g, f, hit, sx, sy, 785, 12, (1.0, 2.6), 7, (K['violet4'], K['violet3'], K['violet1']), L['violet'], gravity=0.14)
    rising_card(c, g, f, hit + 2, sx - 22, sy + 14, sy - 8, life=8, seed=2)
    motes(c, g, t, 787, 8, (4, 8, 84, 48), K['violet3'], K['cyan3'], L['violet'], gain=0.45)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Chispa Arcana
CA_SIGIL = (64.0, 28.0)
CA_MANA = (16.0, 56.0)


def chispa_arcana_frame(f):
    """4 damage and 2 Fuego; Vacío: +2 Agua. She pays her last crystal (the void ring wakes), a spark of violet fire
    hits the sigil and leaves two flames; with Vacío two drops fall on them and the fire and water react in steam."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=0.6)
    sx, sy = CA_SIGIL
    mx, my = CA_MANA
    hit, drop, react = 7, 12, 14
    paid = 2
    void = 0.0 if f < paid else min(1.0, (f - paid + 1) / 3.0) * (1.0 if f < 22 else 0.4)
    mana_row(c, g, mx, my, 1 if f < paid else 0, total=1, void=void, t=t)
    spend(c, g, f, paid, mx, my, seed=791)
    foe_sigil(c, g, sx, sy, t, hit=(f - hit) if hit <= f < react else (f - react - 1) if f > react else -99, r=6.5)
    if 3 <= f <= 6:                                         # the spark: violet core, a fire tail
        u = (f - 3) / 4.0
        x, y = lerp(20, sx, u), lerp(34, sy, u) - math.sin(u * math.pi) * 9
        pu = max(0.0, u - 0.22)
        px_, py_ = lerp(20, sx, pu), lerp(34, sy, pu) - math.sin(pu * math.pi) * 9
        comet(c, g, x, y, px_, py_, (KG['fire1'], KG['fire3'], KG['fire5']), LG['fire'], r=2.2)
        star4(c, g, x, y, 3, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'])
    if f == hit:
        star4(c, g, sx, sy, 8, core=K['white'], col=KG['fire4'], edge=KG['fire3'], light=LG['fire'], gain=1.3)
    sparks(c, g, f, hit, sx, sy, 793, 10, (1.0, 2.4), 6, FIRE_SPARKS, LG['ember'], gravity=0.15)
    if hit < f < react:
        elem_pips(c, g, sx, sy - 12, 'fire', 2, t, age=f - hit - 1)
    # Vacío: two drops fall out of the void ring's light onto the flames
    for j, born in enumerate((drop - 2, drop - 1)):
        a = f - born
        px = sx - 3 + j * 6
        if 0 <= a <= 2:
            y = lerp(0, sy - 12, a / 2.0)
            elem_glyph(c, g, px, y, 'water', 1.0, gain=1.2)
            tr = c.line(px, y - 3, px, y - 8)
            c.put(tr, KG['aqua2'], 0.6)
            g.add(tr, LG['aqua'], 0.3)
        if 3 <= a and f < react:
            elem_glyph(c, g, px, sy - 18, 'water', 1.0)
    reaction_burst(c, g, sx, sy - 12, f - react + 1, 'fire', 'water', size=1.0)
    reaction_sparks(c, g, f, react, sx, sy - 12, 795)
    smoke(c, f, react, sx, sy - 12, 6, 8, seed=797, spread=4, cols=(K['steel1'], K['steel3']))   # the steam
    if react <= f <= react + 3:
        plus_marks(c, g, sx + 9, sy - 2, f - react, count=2, col=KG['pink3'], light=LG['pink'])
    motes(c, g, t, 799, 8, (4, 8, 84, 48), K['violet3'], KG['fire3'], L['violet'], gain=0.45)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Gota
GO_SIGIL = (50.0, 40.0)
GO_TIP = (50.0, 12.0)


def gota_frame(f):
    """2 damage and 2 Agua: a drop swells at the tip of a stalactite, falls on the sigil and splashes; two drops stay."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    drip_cave(c, g, t)
    sx, sy = GO_SIGIL
    tx, ty = GO_TIP
    st = (c.y <= ty) & (np.abs(c.x - tx) <= 3.5 * np.clip((ty - c.y) / 10.0, 0.15, 1))
    c.put(outline_mask(st) & (c.y >= 2), K['ink'])
    c.put(st, KG['rock2'])
    c.put(st & (c.x < tx - 0.5), KG['rock3'])
    hit = 10
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    if f <= 7 or f >= 14:                                     # it swells on the tip
        k = (f + 1) / 8.0 if f <= 7 else (f - 13) / 11.0 * 0.8
        r = 0.8 + 1.4 * ease_in_out(min(1.0, k))
        elem_glyph(c, g, tx, ty + 1 + r * 1.2, 'water', r / 2.0, gain=1.0)
    elif f <= 9:
        y = {8: ty + 8, 9: ty + 18}[f]
        elem_glyph(c, g, tx, y, 'water', 1.2, gain=1.3)
        tr = c.line(tx, y - 4, tx, y - 9)
        c.put(tr, KG['aqua3'], 0.7)
        g.add(tr, LG['aqua'], 0.4)
    if 0 <= age <= 5:                                         # the crown splash and ripples
        for j in range(6):
            ang = math.pi * (0.15 + 0.7 * j / 5)
            d = 2 + age * 1.8
            x = sx + math.cos(ang) * d * 1.3
            y = sy - 6 - math.sin(ang) * d + 0.35 * age * age
            m = c.pixel(x, y) | c.pixel(x, y + 1)
            c.put(m, KG['aqua3'] if age < 3 else KG['aqua2'], 1 - age / 6)
            g.add(m, LG['aqua'], 0.6 * (1 - age / 6))
        ring = ellipse_ring(c, sx, sy + 1, 4 + age * 2.5, 1.5 + age * 0.6, 0.5)
        c.put(ring, KG['aqua3'], 1 - age / 6)
        g.add(ring, LG['aqua'], 0.5 * (1 - age / 6))
    if age == 0:
        star4(c, g, sx, sy - 6, 6, core=K['white'], col=KG['aqua4'], edge=KG['aqua3'], light=LG['aqua'], gain=1.2)
    if hit + 1 <= f <= 23:
        elem_pips(c, g, sx, sy - 12, 'water', 2, t, age=f - hit - 1, a=1.0 if f < 22 else 0.6)
    # a drop from another stalactite falls into the pool now and then
    for born, x in ((3, 24), (17, 77)):
        a = f - born
        if 0 <= a <= 3:
            y = lerp(10, 54, a / 3.0)
            m = c.pixel(x, y) | c.pixel(x, y - 1)
            c.put(m, KG['aqua3'])
            g.add(m, LG['aqua'], 0.3)
        if a == 4:
            ring = ellipse_ring(c, x, 55, 3, 0.8, 0.4)
            c.put(ring, KG['aqua2'])
    motes(c, g, t, 801, 7, (4, 8, 84, 48), KG['aqua3'], KP['heal3'], LG['aqua'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Grieta
GR_SIGIL = (66.0, 30.0)
GR_WARD = (16.0, 38.0)


def grieta_frame(f):
    """5 damage and 2 Tierra; Reacción: +6 block. The enemy already burns; a crack runs over the floor to it and a
    spike of rock bursts up; the earth meets the fire (a reaction) and a ward rises on her side."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, lava=0.4, moon=False)
    sx, sy = GR_SIGIL
    spike_f, react = 9, 11
    foe_sigil(c, g, sx, sy, t, hit=(f - spike_f) if f >= spike_f else -99, r=6.5)
    if f < react or f >= 22:
        elem_pips(c, g, sx, sy - 12, 'fire', 1, t, a=1.0 if f < react else 0.5 * (f - 21))
    # the crack: a zigzag of light opening from the left towards the sigil
    pts = [(8, 52), (16, 54), (23, 51), (31, 55), (39, 52), (47, 55), (55, 52), (62, 54), (sx, 53)]
    reach = 0 if f < 2 else min(len(pts) - 1, f - 1)
    if f >= 22:
        reach = 0
    glow_k = 1.0 if f < 16 else max(0.0, 1 - (f - 16) / 6)
    for (ax, ay), (bx, by) in zip(pts[:reach], pts[1:reach + 1]):
        m = c.line(ax, ay, bx, by)
        c.put(dilate(m) & ~m, KG['rock0'])
        c.put(m, KG['clay4'], glow_k)
        g.add(m, LG['clay'], 0.6 * glow_k)
    if 1 <= reach < len(pts) - 1 and f < spike_f:
        star4(c, g, *pts[reach], 2, core=K['white'], col=KG['clay5'], edge=KG['clay3'], light=LG['clay'])
    # the spike of rock: bursts up under the sigil, stands, crumbles
    h = {9: 10, 10: 16, 11: 18, 12: 18, 13: 17, 14: 15, 15: 12, 16: 8, 17: 4}.get(f, 0)
    if h:
        spk = (c.y <= 53) & (c.y >= 53 - h) & (np.abs(c.x - sx) <= 4.5 * np.clip((c.y - (53 - h)) / h, 0, 1) ** 0.8 + 0.4)
        c.put(outline_mask(spk), K['ink'])
        c.put(spk, KG['clay1'])
        c.put(spk & (c.x < sx), KG['clay3'])
        c.put(spk & (c.x < sx - 1.5) & (c.y < 53 - h * 0.4), KG['clay4'])
        dust_puffs(c, sx, 52, f, spike_f, 6, 1.4, rise=0.4, life=6, seed=811)
    falling_sparks(c, g, f, spike_f, sx, sy + 6, 813, 10, (1.0, 2.6), 9, CLAY_SPARKS, LG['clay'], 53, (0.3, 2.8), gain=0.4)
    if spike_f <= f < react:
        elem_pips(c, g, sx + 6, sy - 12, 'earth', 2, t, age=f - spike_f)
    reaction_burst(c, g, sx, sy - 12, f - react + 1, 'fire', 'earth')
    reaction_sparks(c, g, f, react, sx, sy - 12, 815)
    # Reacción: +6 block — a ward of stone-blue rises on her side
    ward_rings(c, g, GR_WARD[0], GR_WARD[1], f - react - 1, size=11, life=11)
    if f == react + 2:
        star4(c, g, GR_WARD[0], GR_WARD[1] - 12, 4, core=K['white'], col=K['cyan3'], edge=K['cyan2'])
    motes(c, g, t, 817, 7, (4, 8, 84, 48), KG['clay4'], KG['pink3'], LG['clay'], gain=0.4)
    vignette(c, 0.72)
    if f == spike_f:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Lengua de Fuego
LF_HOME = (14.0, 42.0)
LF_SIGIL = (70.0, 32.0)


def candle_crypt(c, g, t):
    """A crypt: an alcove wall with candles, a long low tomb, a flagstone floor."""
    gradient_bg(c, KG['rock0'], KG['rock1'], KG['rock0'], 0.6)
    for x in range(6, AW, 20):
        al = (np.abs(c.x - x - 5) <= 4) & (c.y >= 14) & (c.y <= 30) | c.disc(x + 5, 14, 4)
        c.put(al, KG['rock0'])
        c.put(dilate(al) & ~al, KG['rock3'], 0.6)
        flame(c, g, x + 5, 27, 2.5, 1.0, t, x * 0.1, sway_amp=0.4, side=False, flicks=False)
        c.put(c.rect(x + 4, 28, x + 6, 30), KP['linen2'])
    floor_slabs(c, 50, (KG['rock0'], KG['rock1'], KG['rock2'], KG['rock3']))


def lengua_fuego_frame(f):
    """3 damage and 1 Fuego, for no mana: a tongue of flame licks out of her brazier across the crypt and leaves one
    flame on the sigil."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    candle_crypt(c, g, t)
    hx, hy = LF_HOME
    sx, sy = LF_SIGIL
    hit = 9
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.0)
    bowl = c.disc(hx, hy + 6, 5) & (c.y >= hy + 6) & (c.y <= hy + 8)
    stand = (np.abs(c.x - hx) <= 1) & (c.y > hy + 8) & (c.y <= 50) | (np.abs(c.x - hx) <= 3) & (np.abs(c.y - 50) <= 0.6)
    c.put(outline_mask(bowl | stand), K['ink'])
    c.put(bowl | stand, KP['iron1'])
    c.put(bowl & (c.y < hy + 7), KP['iron2'])
    reach = {5: 0.15, 6: 0.4, 7: 0.7, 8: 0.92, 9: 1.0, 10: 1.0, 11: 0.85, 12: 0.6, 13: 0.35, 14: 0.12}.get(f, 0.0)
    if reach > 0:
        # the tongue: a flame lying on its side, from the brazier to the sigil, licking in a wave
        x0, y0 = hx + 2, hy + 2
        tip = lerp(x0, sx, reach)
        u = np.clip((c.x - x0) / max(1.0, tip - x0), 0, 1)
        wave = np.sin(u * 3 * math.pi - t * 20 * math.pi) * 2.5 * u
        yc = y0 + (sy - y0) * u ** 1.4 + wave - np.sin(u * math.pi) * 5
        w = 3.2 * (1 - u) ** 0.7 + 0.6
        d = np.abs(c.y - yc) / w
        on = (c.x >= x0) & (c.x <= tip + 1)
        lab = np.zeros((c.h, c.w), int)
        lab[on & (d <= 1.0)] = 2
        lab[on & (d <= 0.7) & (u < 0.9)] = 3
        lab[on & (d <= 0.4) & (u < 0.75)] = 4
        lab[on & (d <= 0.2) & (u < 0.45)] = 5
        lab[(lab == 0) & dilate(lab > 0)] = 1
        paint_flame(c, g, lab, 1.1)
        sparks(c, g, f, f - 1, tip, sy, 821 + f, 4, (0.4, 1.0), 3, FIRE_SPARKS, LG['ember'], gravity=0.05)
    flame(c, g, hx, hy + 6, 5.5 if reach == 0 else 3.5, 3.0, t, 0.6, sway_amp=1.0)
    if 0 <= age <= 3:
        star4(c, g, sx, sy, {0: 7, 1: 5, 2: 3, 3: 2}[age], core=K['white'], col=KG['fire4'], edge=KG['fire3'], light=LG['fire'], gain=1.2)
    sparks(c, g, f, hit, sx, sy, 825, 8, (0.8, 2.0), 6, FIRE_SPARKS, LG['ember'], gravity=0.15)
    if hit <= f <= 23:
        elem_pips(c, g, sx, sy - 12, 'fire', 1, t, age=f - hit, a=1.0 if f < 22 else 0.6)
    motes(c, g, t, 827, 7, (4, 8, 84, 48), KG['fire4'], KG['fire2'], LG['ember'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Marea
MR_WARD = (24.0, 30.0)
MR_SIGIL = (70.0, 22.0)
MR_MANA = (14.0, 57.0)


def marea_frame(f):
    """6 block and 2 Agua; Vacío: +4 block. The tide rises on her side and curls into a ward, its spray carries two
    drops to the sigil; with her last crystal spent the void wakes and the tide rises higher: a second, larger ward."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    sea_cliff(c, g, t, moon=(46, 10))
    sx, sy = MR_SIGIL
    wx, wy = MR_WARD
    paid = 1
    void = 0.0 if f < paid else min(1.0, (f - paid + 1) / 3.0) * (1.0 if f < 22 else 0.4)
    foe_sigil(c, g, sx, sy, t, hit=(f - 9) if 9 <= f <= 12 else -99, r=6.0)
    # the tide: a wave that swells under the ward twice (the second time higher, with Vacío)
    swell = {3: 0.3, 4: 0.6, 5: 0.85, 6: 1.0, 7: 0.9, 8: 0.7, 9: 0.55, 10: 0.5, 11: 0.65, 12: 0.9, 13: 1.15,
             14: 1.3, 15: 1.2, 16: 1.0, 17: 0.8, 18: 0.6, 19: 0.45, 20: 0.3, 21: 0.15}.get(f, 0.0)
    if swell > 0:
        crest = 50 - 14 * swell
        xs = c.x - wx
        top = crest + (xs / 9.0) ** 2 * 2 + np.sin(xs * 0.5 + t * 8 * math.pi) * 0.8
        wave = (c.y >= top) & (np.abs(xs) <= 18) & (c.y <= 52)
        c.put(outline_mask(wave) & (c.y < 52), KG['sea0'])
        c.put(wave, KG['aqua1'])
        c.put(wave & (c.y < top + 3), KG['aqua2'])
        c.put(wave & (c.y < top + 1.2), KG['aqua4'])
        g.add(wave & (c.y < top + 3), LG['aqua'], 0.35)
        sparks(c, g, f, f - 1, wx, crest, 831 + f, 4, (0.4, 1.2), 3, AQUA_SPARKS, LG['aqua'], gravity=0.2, spread=(0.5, 2.6), gain=0.6)
    # ward 6, then (Vacío) the larger ward +4
    ward_rings(c, g, wx, wy, f - 6, size=10, life=16)
    if f >= 13:
        ward_rings(c, g, wx, wy, f - 13, size=15, life=10)
        if f == 14:
            star4(c, g, wx, wy - 12, 4, core=K['white'], col=K['cyan3'], edge=K['cyan2'])
    # the spray carries two drops to the sigil
    for j, born in enumerate((6, 7)):
        a = f - born
        if 0 <= a <= 2:
            u = (a + 1) / 3.0
            elem_glyph(c, g, lerp(wx + 6, sx - 3 + j * 6, u), lerp(wy - 4, sy - 12, u) - math.sin(u * math.pi) * 8, 'water', 1.0, gain=1.2)
    if 9 <= f <= 23:
        elem_pips(c, g, sx, sy - 12, 'water', 2, t, age=f - 9, a=1.0 if f < 22 else 0.6)
    mana_row(c, g, MR_MANA[0], MR_MANA[1], 1 if f < paid else 0, total=1, void=void, t=t)
    spend(c, g, f, paid, *MR_MANA, seed=833)
    motes(c, g, t, 835, 7, (4, 8, 84, 48), KG['aqua3'], K['cyan3'], LG['aqua'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Muro de Roca
MW_SIGIL = (72.0, 24.0)


def muro_roca_frame(f):
    """12 block and 2 Tierra: slabs of rock heave up out of the canyon floor into a wall, a ward settles on it and two
    chips fly from its top to the sigil."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t)
    sx, sy = MW_SIGIL
    foe_sigil(c, g, sx, sy, t, hit=(f - 13) if 13 <= f <= 16 else -99, r=6.0)
    slabs = ((22, 7, 2, 21), (33, 6, 3, 25), (44, 7, 4, 19))
    for i, (x, w, born, h) in enumerate(slabs):
        a = f - born
        if f >= 21:
            k = max(0.0, 1 - (f - 20) / 4.0)                      # it sinks back as the loop closes
        elif a < 0:
            k = 0.0
        else:
            k = min(1.0, ease_out((a + 1) / 3.0) * 1.08) if a < 3 else 1.0
        if k <= 0:
            continue
        top = 52 - h * k
        lean = (i - 1) * 0.6
        sl = (c.y >= top + np.abs(c.x - x) * 0.25) & (c.y <= 52) & (np.abs(c.x - x - (52 - c.y) * lean * 0.05) <= w)
        c.put(outline_mask(sl), K['ink'])
        c.put(sl, KG['rock2'])
        c.put(sl & (c.x < x - 1), KG['rock3'])
        c.put(sl & (c.x > x + w - 2), KG['rock1'])
        c.put(sl & (np.abs(c.y - (top + h * 0.45)) <= 0.5), KG['rock1'])
        if 0 <= a <= 6:
            dust_puffs(c, x, 51, f, born, 5, 1.2, rise=0.4, life=6, seed=841 + i)
            falling_sparks(c, g, f, born, x, top, 843 + i, 5, (0.6, 1.6), 7, CLAY_SPARKS, LG['clay'], 52, (0.6, 2.5), gain=0.3)
    if f == 4:
        shake(c, g, 0, 1)
    ward_rings(c, g, 33, 32, f - 7, size=17, life=14)
    if f == 8:
        star4(c, g, 33, 18, 5, core=K['white'], col=K['cyan3'], edge=K['cyan2'])
    for j, born in enumerate((10, 11)):                          # two chips fly to the sigil
        a = f - born
        if 0 <= a <= 2:
            u = (a + 1) / 3.0
            elem_glyph(c, g, lerp(40 + j * 4, sx - 3 + j * 6, u), lerp(30, sy - 12, u) - math.sin(u * math.pi) * 9, 'earth', 0.9)
    if 13 <= f <= 23:
        elem_pips(c, g, sx, sy - 12, 'earth', 2, t, age=f - 13, a=1.0 if f < 22 else 0.6)
    motes(c, g, t, 845, 6, (4, 8, 84, 48), KG['clay4'], K['cyan3'], LG['clay'], gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Piedra
PI_HOME = (20.0, 30.0)
PI_SIGIL = (68.0, 30.0)


def rock(c, g, x, y, r, spin, gain=0.0):
    """A floating stone, faceted, its facets turning with `spin`."""
    ang = np.arctan2(c.y - y, c.x - x) - spin
    lob = 1 + 0.14 * np.cos(ang * 5) + 0.06 * np.cos(ang * 3 + 1)
    d = np.hypot(c.x - x, c.y - y) / (r * lob)
    m = d <= 1.0
    c.put(outline_mask(m), K['ink'])
    c.put(m, KG['clay1'])
    face = np.cos(ang * 5) > 0.2
    c.put(m & ((c.x - x) + (c.y - y) < r * 0.3), KG['clay2'])
    c.put(m & face & ((c.x - x) + (c.y - y) < 0), KG['clay3'])
    c.put(m & (d < 0.5) & ((c.x - x) + (c.y - y) < -r * 0.4), KG['clay4'])
    rn = m & (np.abs(d - 0.55) < 0.12) & (np.sin(ang * 4) > 0.3)       # a rune carved into it glows
    c.put(rn, KG['clay5'])
    g.add(rn, LG['clay'], 0.5 + gain)
    return m


def piedra_frame(f):
    """5 damage and 2 Tierra: a stone hangs over her rune circle, turning; it pulls back, is flung and smashes on the
    sigil; a new stone rises out of the circle."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, moon=True)
    hx, hy = PI_HOME
    sx, sy = PI_SIGIL
    hit = 11
    age = f - hit
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    power_ring(c, g, hx, 52, 11, 2.2, t, 0.8, col=KG['clay3'], light=LG['clay'])
    bob = math.sin(t * 2 * math.pi * 2) * 1.0
    if f <= 8:
        pull = {6: 1.5, 7: 3.0, 8: 4.0}.get(f, 0.0)
        rock(c, g, hx - pull, hy + bob - pull * 0.4, 5.0, t * 2 * math.pi + f * 0.6, gain=0.15 * pull)
        if f >= 6:
            converge(c, g, f, hx - pull, hy, 5, 4, 851, 7, 10, (KG['clay5'], KG['clay3']), LG['clay'])
    elif f <= 10:
        u = {9: 0.45, 10: 0.85}[f]
        x, y = lerp(hx, sx, u), lerp(hy, sy, u) - math.sin(u * math.pi) * 6
        speed_lines(c, g, x, y, 1, 0, 1, 853 + f, count=5, spread=5, length=(6, 10), back=6)
        rock(c, g, x, y, 5.0, f * 1.4)
    if 0 <= age <= 3:
        star4(c, g, sx, sy, {0: 9, 1: 6, 2: 4, 3: 2}[age], core=K['white'], col=KG['clay5'], edge=KG['clay3'], light=LG['clay'], gain=1.2)
    falling_sparks(c, g, f, hit, sx, sy, 855, 14, (1.2, 3.0), 9, CLAY_SPARKS, LG['clay'], 52, (-0.6, 3.6), gain=0.5)
    for i in range(5):                                         # chunks of the stone fly apart
        a = f - hit
        if 1 <= a <= 6:
            ang = -0.8 + i * 0.8
            x = sx + math.cos(ang) * a * 2.2
            y = sy - math.sin(ang) * a * 2.2 + 0.25 * a * a
            ch = stone_mask(c, x, y, 1.4, 1.2)
            c.put(outline_mask(ch), K['ink'], 1 - a / 7)
            c.put(ch, KG['clay2'], 1 - a / 7)
    dust_puffs(c, sx, sy + 4, f, hit, 6, 1.2, rise=0.6, life=6, seed=857)
    if hit + 1 <= f <= 23:
        elem_pips(c, g, sx, sy - 12, 'earth', 2, t, age=f - hit - 1, a=1.0 if f < 22 else 0.6)
    if f >= 15:                                                 # a new stone rises from the circle
        k = ease_out((f - 14) / 9.0)
        rock(c, g, hx, lerp(52, hy + bob, k), 1.5 + 3.5 * k, t * 2 * math.pi + f * 0.6)
    motes(c, g, t, 859, 6, (4, 8, 84, 48), KG['clay4'], K['violet3'], LG['clay'], gain=0.35)
    vignette(c, 0.72)
    if f == hit:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Ráfaga
RF_SIGIL = (64.0, 30.0)


def rafaga_frame(f):
    """3 damage, 1 Aire, and it hits again for 3: two blades of wind cut across the sigil one after the other."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    windy_heath(c, g, t)
    sx, sy = RF_SIGIL
    hits = (7, 12)
    last = max([h for h in hits if f >= h], default=-99)
    foe_sigil(c, g, sx, sy, t, hit=(f - last) if last > 0 else -99, r=6.5)
    pal = (KG['air1'], KG['air2'], KG['air3'], KG['air4'])
    for j, h in enumerate(hits):
        a = f - h
        cx, cy = (sx - 4, sy + 18) if j == 0 else (sx - 4, sy - 18)
        head0 = math.radians(150) if j == 0 else math.radians(-150)
        if -2 <= a <= 3:
            q = (a + 2) / 5.0
            direction = -1 if j == 0 else 1
            head = head0 + direction * q * 2.0
            crescent(c, g, cx, cy, 20, head, 1.4 * (1 - 0.6 * max(0, q - 0.5)), direction, 4.5 * (1 - 0.5 * q), pal, LG['air'],
                     a=1.0 - max(0.0, q - 0.6) * 1.8, dash=a >= 2, gain=1.2)
        if a == 0:
            star4(c, g, sx, sy, 8, core=K['white'], col=KG['air4'], edge=KG['air3'], light=LG['air'], gain=1.3)
        sparks(c, g, f, h, sx, sy, 861 + j, 9, (1.0, 2.4), 6, AIR_SPARKS, LG['air'], gravity=0.05)
        for i in range(4):                                     # leaves torn off by the cut
            b = f - h
            if 1 <= b <= 6:
                x = sx + (b * 2.5 + i * 3) * (1 if j == 0 else -0.6)
                y = sy - 4 + i * 3 + math.sin(b + i) * 2 + (b * 0.8 if j else -b * 0.6)
                lf = c.disc(x, y, 1.0) | c.pixel(x + 1, y)
                c.put(lf, KP['leaf2'], 1 - b / 7)
    if f >= hits[0] + 1:
        elem_pips(c, g, sx, sy - 12, 'air', 1, t, age=f - hits[0] - 1, a=1.0 if f < 22 else 0.6)
    if hits[1] <= f <= hits[1] + 3:
        plus_marks(c, g, sx + 9, sy + 2, f - hits[1], count=2, col=KG['air4'], light=LG['air'])
    motes(c, g, t, 865, 7, (4, 8, 84, 48), KG['air3'], KG['air2'], LG['air'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Visión del Caos
VC_SIGILS = ((62.0, 16.0), (76.0, 30.0), (60.0, 42.0))
VC_PILE = (18.0, 44.0)
VC_EYE = (30.0, 16.0)


def chaos_eye(c, g, x, y, open_, t):
    """An eye of chaos hanging in the air: a magenta almond with a slit pupil and rays; open_ 0..1."""
    if open_ <= 0.02:
        return
    dx, dy = c.x - x, c.y - y
    h = 4.2 * open_
    al = (np.abs(dx) <= 8) & (np.abs(dy) <= h * np.clip(1 - (dx / 8.0) ** 2, 0, 1) ** 0.5)
    c.put(dilate(al) & ~al, K['ink'])
    c.put(al, KG['pink1'])
    c.put(al & (np.abs(dy) < h * 0.6), KG['pink2'])
    iris = c.disc(x, y, 3.2 * min(1.0, open_ * 1.3)) & al
    c.put(iris, KG['pink3'])
    pupil = (np.abs(dx) <= 0.6) & (np.abs(dy) <= 2.6) & al
    c.put(pupil, KG['void0'])
    g.add(al, LG['pink'], 0.4 * open_)
    g.add(iris, LG['pink'], 0.5 * open_)
    ang = np.arctan2(dy, dx)
    rays = (np.hypot(dx, dy) > 9) & (np.hypot(dx, dy) < 12) & (((ang / (2 * math.pi) * 12 + t * 2) % 1) < 0.3)
    c.put(rays, K['violet3'], open_)
    g.add(rays, L['violet'], 0.5 * open_)


def vision_caos_frame(f):
    """1 damage to all for each card in her draw pile: an eye of chaos opens over the pile and every card in it lights
    up in turn and fires a shard at one of the three sigils."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=0.4)
    open_ = {0: 0.0, 1: 0.3, 2: 0.6, 3: 0.9}.get(f, 1.0 if f <= 19 else max(0.0, 1 - (f - 19) / 4.0))
    chaos_eye(c, g, *VC_EYE, open_, t)
    n = 5
    px, py = VC_PILE
    for i, (sx, sy) in enumerate(VC_SIGILS):
        lasts = [5 + k * 2 for k in range(n) if (5 + k * 2 + 1) <= f and k % 3 == i]
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=(f - lasts[-1] - 1) if lasts else -99, r=5.0)
    for k in range(n):                                              # the pile, the card on top lit in turn
        lit = 5 + k * 2 <= f <= 5 + k * 2 + 1
        paint_card(c, g, px - 2 * k, py - 2 * k, 1.0, glow=0.8 if lit else 0.0)
    for k in range(n):
        born = 5 + k * 2
        a = f - born
        sx, sy = VC_SIGILS[k % 3]
        x0, y0 = px - 2 * (n - 1), py - 2 * (n - 1) - 6
        if 0 <= a <= 1:
            u = (a + 1) / 2.0
            x, y = lerp(x0, sx, u), lerp(y0, sy, u) - math.sin(u * math.pi) * 8
            pu = u - 0.35
            comet(c, g, x, y, lerp(x0, sx, pu), lerp(y0, sy, pu) - math.sin(pu * math.pi) * 8, (KG['pink1'], KG['pink3'], KG['pink4']), LG['pink'], r=1.4)
        if a == 2:
            star4(c, g, sx, sy, 5, core=K['white'], col=KG['pink4'], edge=KG['pink3'], light=LG['pink'], gain=1.2)
        sparks(c, g, f, born + 2, sx, sy, 871 + k, 6, (0.8, 1.8), 5, PINK, LG['pink'], gravity=0.1, gain=0.8)
    if 3 <= f <= 19:                                                # the eye's gaze down on the pile
        beam = c.line(VC_EYE[0], VC_EYE[1] + 4, px - 4, py - 12)
        c.put(beam, KG['pink2'], 0.35)
        g.add(beam, LG['pink'], 0.2)
    motes(c, g, t, 875, 7, (4, 8, 84, 48), KG['pink3'], K['violet3'], LG['pink'], gain=0.4)
    vignette(c, 0.72)
    return c, g


ILLUSTRATIONS = {
    'bola_fuego': bola_fuego_frame,
    'brisa': brisa_frame,
    'chispa': chispa_frame,
    'chispa_arcana': chispa_arcana_frame,
    'gota': gota_frame,
    'grieta': grieta_frame,
    'lengua_fuego': lengua_fuego_frame,
    'marea': marea_frame,
    'muro_roca': muro_roca_frame,
    'piedra': piedra_frame,
    'rafaga': rafaga_frame,
    'vision_caos': vision_caos_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
