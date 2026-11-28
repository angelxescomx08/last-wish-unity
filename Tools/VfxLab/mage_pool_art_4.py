"""Animated pixel-art illustrations for the mage's loot cards, fourth batch: the 10 epics and legendaries (88x64,
24 frames at 12 fps, seamless loop). Same vocabulary as mage_pool_art.py and docs/art-style.md.
"""
import math

import numpy as np

from pixelkit import Canvas, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, frac, gradient_bg, vignette, star4, motes, outline_mask
from mage_art import twinkling_stars, sparks, ellipse_ring, flame, paint_flame, hex_cells
from warrior_art import shake, dust_puffs, falling_sparks
from rogue_pool_art import speed_lines, converge
from rogue_pool_art_2 import paint_card
from rogue_pool_art_3 import plus_marks, rising_card
from rogue_pool_art_4 import comet
from rogue_pool_art_5 import power_ring
from warrior_pool_art import foe_sigil, heart_mask, floor_slabs
from mage_pool_art import (KG, LG, ELEM, PINK, FIRE_SPARKS, AQUA_SPARKS, CLAY_SPARKS, AIR_SPARKS, lerp, ward_rings,
                           swirl_mask, elem_glyph, elem_pips, elem_orb, reaction_burst, reaction_sparks, mana_row, spend,
                           smoke, fire_burst, bolt_lightning, night_badlands, arcane_hall, rock)
from mage_pool_art_3 import storm_sky

CRIM_SPARKS = (KG['crim5'], KG['crim3'], KG['crim1'])
CYAN_SPARKS = (K['white'], K['cyan3'], K['cyan1'])


def ease_in(u):
    return u * u


def elem_comet(c, g, f, born, x0, y0, x1, y1, kind, life=3, arc=0.0, r=2.2):
    """An orb of one element flying from (x0, y0) to (x1, y1) over `life` frames with a tapering trail; `arc` bows the
    path upwards. True on its last frame (it lands on the next)."""
    a = f - born
    if not 0 <= a < life:
        return False
    (o, d, m_, l_, b), light = ELEM[kind]

    def at(u):
        return lerp(x0, x1, u), lerp(y0, y1, u) - math.sin(u * math.pi) * arc

    u = ease_in_out((a + 1) / life)
    x, y = at(u)
    px, py = at(max(0.0, u - 0.35))
    comet(c, g, x, y, px, py, (o, m_, l_), light, r=r * 0.8, gain=0.8)
    elem_orb(c, g, x, y, kind, r, f / FRAMES)
    return a == life - 1


def rain(c, g, t, seed, count=40, bottom=52, a=0.8):
    """Slanted streaks of rain over the whole picture (four falls per loop)."""
    rng = np.random.default_rng(seed)
    for i in range(count):
        x0, ph = rng.uniform(-10, 98), rng.random()
        u = frac(t * 4 + ph)
        x, y = x0 + u * 6, -4 + u * 60
        if y > bottom:
            continue
        ln = c.line(x, y, x - 1.5, y - 4)
        c.put(ln, KG['aqua2'] if i % 3 else KG['aqua3'], a)
        g.add(ln, LG['aqua'], 0.15)


def strike_ring(c, g, x, y, age, col, light, life=5, squash=1.2, start=4, step=4):
    """The ring a hit throws out, growing and fading."""
    if not 0 <= age < life:
        return
    rr = np.hypot(c.x - x, (c.y - y) * squash)
    band = np.abs(rr - (start + age * step)) <= 0.7
    k = 1 - age / life
    c.put(band, col, k)
    g.add(band, light, 0.8 * k)


# ---------------------------------------------------------------------------------------- Avalancha
AL_SIGIL = (73.0, 38.0)
AL_TOP = (4.0, 8.0)
AL_FOOT = (58.0, 47.0)
AL_K = (AL_FOOT[1] - AL_TOP[1]) / (AL_FOOT[0] - AL_TOP[0])
AL_ROCKS = (5.6, 4.0, 4.8, 3.6)                                   # the base hit, then one more per Tierra
AL_START, AL_DUR = 6, 6


def mountainside(c, g, t):
    """A steep mountainside at night, falling from the top left to a ledge on the right; far peaks behind."""
    gradient_bg(c, K['night0'], K['night2'], K['vio1'], 0.6)
    twinkling_stars(c, g, t, 1201, 12, (30, 2, 86, 26))
    far = c.poly([(28, 36), (42, 22), (52, 28), (64, 16), (78, 28), (88, 24), (88, 52), (28, 52)])
    c.put(far, K['vio1'])
    c.put(far & ~shift(far, 0, 1), K['vio2'])
    surf = np.where(c.x <= AL_FOOT[0], AL_TOP[1] + (c.x - AL_TOP[0]) * AL_K, AL_FOOT[1]) + np.sin(c.x * 0.9) * 0.5
    mtn = c.y >= surf
    c.put(mtn, KG['rock1'])
    c.put(mtn & ~shift(mtn, 0, 1), KG['rock3'])
    c.put(mtn & (((c.y - surf) * 0.8 + c.x * 0.15) % 7 < 0.8) & (c.y - surf > 2), KG['rock2'])
    c.put(mtn & (((c.y - surf) * 0.6 - c.x * 0.3) % 11 < 0.7) & (c.y - surf > 4), KG['rock0'])
    c.put(c.rect(0, 52, AW - 1, AH - 1) & mtn, KG['rock0'], 0.5)


def al_path(u, r):
    """Where boulder of radius r is at u (0 = off the top, 1 = on the sigil): down the slope, then a hop."""
    sx, sy = AL_SIGIL
    if u <= 0.82:
        v = u / 0.82
        x = lerp(AL_TOP[0] - 8, AL_FOOT[0], v)
        y = AL_TOP[1] + (x - AL_TOP[0]) * AL_K
        n = math.hypot(AL_K, 1.0)
        return x + AL_K / n * (r + 0.4), y - 1 / n * (r + 0.4)
    v = (u - 0.82) / 0.18
    x0 = AL_FOOT[0] + AL_K / math.hypot(AL_K, 1) * (r + 0.4)
    y0 = AL_FOOT[1] - (r + 0.4) / math.hypot(AL_K, 1)
    return lerp(x0, sx - 3, v), lerp(y0, sy, v) - math.sin(v * math.pi) * 5


def avalancha_frame(f):
    """6 damage, +4 for each Tierra on the enemy: the three stones on the sigil flare one after another and each calls a
    boulder from the summit; the boulders tumble down the mountainside raising dust and crash into the sigil one by one."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    mountainside(c, g, t)
    sx, sy = AL_SIGIL
    arrivals = [AL_START + i + AL_DUR for i in range(len(AL_ROCKS))]
    past = [a for a in arrivals if a <= f]
    foe_sigil(c, g, sx, sy, t, hit=(f - past[-1]) if past else -99, r=6.0)
    for i in range(3):                                              # the stones, and the call each sends up the slope
        px = sx + (i - 1) * 6
        fl = 2 + i
        elem_glyph(c, g, px, sy - 11, 'earth', 1.35 if f == fl else 1.0, gain=1.8 if f == fl else 1.0, t=t + i * 0.17)
        if f == fl:
            star4(c, g, px, sy - 15, 3, core=K['white'], col=KG['clay5'], edge=KG['clay3'], light=LG['clay'])
        a = f - fl
        if 0 <= a <= 1:
            u = (a + 1) / 2.0
            hx, hy = lerp(px, 8, u), lerp(sy - 11, 6, u) - math.sin(u * math.pi) * 6
            tx, ty = lerp(px, 8, max(0.0, u - 0.4)), lerp(sy - 11, 6, max(0.0, u - 0.4))
            comet(c, g, hx, hy, tx, ty, (KG['clay1'], KG['clay3'], KG['clay5']), LG['clay'], r=1.4)
        if a == 2:
            dust_puffs(c, 8, 8, f, f, 3, 3, rise=0.3, life=4, seed=1203 + i)
    if 5 <= f <= 8:                                                 # the summit gives way
        dust_puffs(c, 6, 9, f, 5, 5, 5, rise=0.2, life=5, seed=1205)
    for i, r in enumerate(AL_ROCKS):
        p = (f - AL_START - i) / AL_DUR
        if 0 <= p < 1:
            u = p ** 1.5
            x, y = al_path(u, r)
            for k in (3, 2, 1):                                     # the dust it raises behind it
                uk = u - 0.06 * k
                if 0 < uk <= 0.82:
                    qx, qy = al_path(uk, 0.0)
                    m = c.disc(qx - 1, qy - 1, 1.4 + k * 0.8)
                    c.put(m, K['dust0'], 0.55 / k + 0.15)
                    c.put(m & c.disc(qx - 1.6, qy - 1.8, 1 + k * 0.5), K['dust1'], 0.4 / k)
            rock(c, g, x, y, r, -u * 70 / max(r, 1), gain=0.3)
            if u > 0.82:
                speed_lines(c, g, x - 4, y, 1, -0.3, 1, 1207 + i * 7 + f, count=3, spread=4, length=(4, 8), back=2)
        arr = arrivals[i]
        if f == arr:
            star4(c, g, sx - 3, sy, (11, 8, 9, 7)[i], core=K['white'], col=KG['clay5'], edge=KG['clay3'], light=LG['clay'], gain=1.3)
            strike_ring(c, g, sx - 2, sy, 0, KG['clay4'], LG['clay'])
        strike_ring(c, g, sx - 2, sy, f - arr, KG['clay4'], LG['clay'], life=4)
        sparks(c, g, f, arr, sx - 3, sy, 1211 + i, 9, (1.0, 2.6), 7, CLAY_SPARKS, LG['clay'], gravity=0.3)
        dust_puffs(c, sx - 2, sy + 6, f, arr, 4, 6, rise=0.5, life=7, seed=1215 + i, big=1.2)
    motes(c, g, t, 1219, 6, (4, 8, 84, 48), KG['clay4'], K['violet3'], LG['clay'], gain=0.35)
    vignette(c, 0.72)
    if f in arrivals:
        shake(c, g, 1 if f % 2 else -1, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Catalizador
CA_CRYSTAL = (22.0, 24.0)
CA_SIGIL = (64.0, 34.0)


def catalyst_crystal(c, g, x, y, t, flare=0.0):
    """A pink catalyst crystal floating over its rune circle and turning: a long octahedron, faces lit in turn."""
    turn = t * 2 * math.pi * 2
    w = 4.2 * (0.55 + 0.45 * abs(math.cos(turn)))
    dx, dy = c.x - x, c.y - y
    m = np.abs(dx) / w + np.abs(dy) / 7.5 <= 1.0
    split = w * 0.55 * math.sin(turn)
    c.put(outline_mask(m), KG['pink0'])
    c.put(m, KG['pink1'])
    c.put(m & (dx < split), KG['pink2'])
    c.put(m & (dx < split) & (dy < 0), KG['pink3'])
    c.put(m & (np.abs(dx - split) < 0.5), KG['pink4'])
    c.put(c.pixel(x + split * 0.5 - 0.5, y - 3), K['white'])
    if flare > 0:
        c.put(m, K['white'], 0.6 * flare)
    g.add(m, LG['pink'], 0.5 + flare)
    g.add(c.disc(x, y, 9), LG['pink'], 0.12 + 0.3 * flare)
    return m


def catalizador_frame(f):
    """Your next reaction this turn happens twice: a catalyst crystal flares and marks the burning sigil with a pink
    ring; a drop of water lands, the reaction bursts, and the ring makes it burst a second time."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=0.4)
    cx, cy = CA_CRYSTAL
    sx, sy = CA_SIGIL
    power_ring(c, g, cx, cy + 13, 9, 2.4, t, 0.7, col=KG['pink2'], light=LG['pink'])
    flare = {2: 0.6, 3: 1.0, 4: 0.5}.get(f, 0.0)
    catalyst_crystal(c, g, cx, cy + math.sin(t * 2 * math.pi) * 1.5, t, flare)
    if 2 <= f <= 4:
        converge(c, g, f, cx, cy, 0, 3, 1301, 8, 10, (KG['pink4'], KG['pink2']), LG['pink'])
    react1, react2 = 9, 14
    foe_sigil(c, g, sx, sy, t, hit=(f - react2) if f >= react2 else (f - react1) if f >= react1 else -99, r=6.0)
    a = f - 3                                                       # the crystal's mark flies to the sigil
    if 0 <= a <= 2:
        u = ease_in_out((a + 1) / 3.0)
        hx, hy = lerp(cx + 4, sx, u), lerp(cy, sy, u) - math.sin(u * math.pi) * 10
        px, py = lerp(cx + 4, sx, max(0.0, u - 0.4)), lerp(cy, sy, max(0.0, u - 0.4)) - math.sin(max(0.0, u - 0.4) * math.pi) * 10
        comet(c, g, hx, hy, px, py, (KG['pink1'], KG['pink2'], KG['pink4']), LG['pink'], r=1.6)
    if 6 <= f < react2:                                             # the mark: a pink ring turning round the sigil
        k = min(1.0, (f - 5) / 2.0)
        ring = ellipse_ring(c, sx, sy, 10, 7, 0.55)
        ang = np.arctan2(c.y - sy, c.x - sx)
        dash = ((ang / (2 * math.pi) * 6 + t * 6) % 1) < 0.55
        c.put(ring & dash, KG['pink3'], k)
        c.put(ring & ~dash, KG['pink1'], 0.6 * k)
        g.add(ring & dash, LG['pink'], 0.7 * k)
        if f == react1 + 1:
            c.put(ring, KG['pink4'])
    sparks(c, g, f, react2, sx, sy, 1305, 14, (1.4, 2.6), 6, PINK, LG['pink'], gravity=0.05)
    gx = sx - 4
    if f < react1 - 1:                                              # Fuego on the sigil, back again as the loop closes
        elem_glyph(c, g, gx, sy - 12, 'fire', t=t)
    elif f >= 19:
        elem_glyph(c, g, gx, sy - 12, 'fire', a=min(1.0, (f - 18) / 4.0), t=t)
    elem_comet(c, g, f, 5, 86, 2, sx + 4, sy - 12, 'water', life=3)
    if f == 8:
        elem_pips(c, g, sx + 4, sy - 12, 'water', 1, t, age=0)
    for react in (react1, react2):
        if react == react2 and f == react2 - 1:                     # the echo: the glyphs come back for the second
            for k, kind in ((0, 'fire'), (1, 'water')):
                elem_glyph(c, g, sx - 4 + k * 8, sy - 12, kind, 0.9, a=0.7, gain=1.4, t=t)
        reaction_burst(c, g, sx, sy - 12, f - react + 1, 'fire', 'water', size=1.0 if react == react1 else 1.2)
        reaction_sparks(c, g, f, react, sx, sy - 12, 1307 + react)
        smoke(c, f, react + 1, sx, sy - 14, 5, 8, seed=1311 + react, spread=5, cols=(KG['aqua3'], KG['aqua4']))
    motes(c, g, t, 1313, 8, (4, 8, 84, 48), KG['pink3'], K['violet3'], LG['pink'], gain=0.4)
    vignette(c, 0.72)
    if f in (react1, react2):
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Combustión
CB_SIGILS = ((20.0, 36.0), (44.0, 28.0), (68.0, 36.0))
CB_MANA = (44.0, 58.0)
CB_PIPS = (2, 3, 2)


def combustion_frame(f):
    """Consumes the enemy's Fuego for triple damage; Vacío: on every enemy. She spends her last two crystals (the void
    wakes), the flames on the three sigils sink into them, the sigils glow white-hot and blow up one after another."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, lava=1.0)
    paid, back = 1, 21
    void = 0.0 if f < paid else (min(1.0, (f - paid + 1) / 3.0) if f < back else max(0.0, 1 - (f - back + 1) / 3.0))
    mana_row(c, g, CB_MANA[0], CB_MANA[1], 0 if paid <= f <= back else 2, total=2, void=void, t=t)
    for i in range(2):
        spend(c, g, f, paid, CB_MANA[0] + (i - 0.5) * 7, CB_MANA[1], seed=1401 + i)
        if f == back + 1:
            star4(c, g, CB_MANA[0] + (i - 0.5) * 7, CB_MANA[1], 3, core=K['white'], col=KG['mana3'], edge=KG['mana2'], light=LG['mana'])
    booms = (9, 8, 10)
    sink0, sink1 = 3, 7
    for i, (sx, sy) in enumerate(CB_SIGILS):
        boom = booms[i]
        a = f - boom
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=a if a >= 0 else -99, r=5.5 if i != 1 else 6.5)
        n = CB_PIPS[i]
        if f < sink0:
            elem_pips(c, g, sx, sy - 10, 'fire', n, t, spacing=5)
        elif f < sink1:                                             # the flames sink into the sigil
            u = ease_in((f - sink0 + 1) / (sink1 - sink0 + 1))
            for j in range(n):
                px = sx + (j - (n - 1) / 2) * 5 * (1 - u)
                elem_glyph(c, g, px, lerp(sy - 10, sy, u), 'fire', 1 - 0.6 * u, gain=1 + u, t=t + j * 0.17)
        elif f >= 18:
            k = min(1.0, (f - 17) / 5.0)
            elem_pips(c, g, sx, sy - 10, 'fire', n, t, a=k, spacing=5)
        if sink0 + 1 <= f < boom:                                   # white-hot
            k = (f - sink0) / (boom - sink0)
            hot = c.disc(sx, sy, 7 + i % 2)
            c.put(ellipse_ring(c, sx, sy, 7 + 2 * k, 6 + 2 * k, 0.6), KG['fire3'], k)
            c.put(c.disc(sx, sy, 2 + 2 * k), KG['fire4'], k)
            g.add(hot, LG['fire'], 0.6 * k)
        if a == 0:
            star4(c, g, sx, sy, 12 if i == 1 else 9, core=K['white'], col=KG['fire5'], edge=KG['fire3'], light=LG['fire'], gain=1.5)
        fire_burst(c, g, sx, sy, a, r=11 if i == 1 else 9, seed=i * 2)
        strike_ring(c, g, sx, sy, a, KG['fire3'], LG['fire'], life=5)
        falling_sparks(c, g, f, boom, sx, sy, 1405 + i, 10, (1.0, 2.6), 8, FIRE_SPARKS, LG['ember'], 52, (0.2, 2.9))
        smoke(c, f, boom + 3, sx, sy - 4, 5, 10, seed=1409 + i, spread=4, big=1.2)
    motes(c, g, t, 1413, 8, (4, 8, 84, 48), KG['fire4'], KG['fire2'], LG['ember'], gain=0.45)
    vignette(c, 0.72)
    if f in booms:
        shake(c, g, 1 if f % 2 else -1, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Corazón Ígneo
CI_HEART = (44.0, 20.0)
CI_SIGILS = ((14.0, 44.0), (44.0, 47.0), (74.0, 44.0))


def fire_heart(c, g, x, y, t, beat=0.0):
    """A heart of living fire: magma skin, glowing veins, a white core, a crown of flames; it swells on `beat`."""
    s = 1.05 + 0.25 * beat
    for dx, h, ph in ((-3.4, 6.0, 0.1), (3.4, 6.5, 0.6), (0.0, 4.0, 0.35)):
        flame(c, g, x + dx * s, y - 2.5 * s, (h + 3 * beat) * s, 2.4 * s, t, ph, sway_amp=0.8, side=False, gain=0.9 + beat)
    m = heart_mask(c, x, y, s)
    inner = erode(m)
    c.put(outline_mask(m), KG['fire0'])
    c.put(m, KG['lava1'])
    c.put(inner, KG['fire1'])
    c.put(erode(inner), KG['fire2'])
    ang = np.arctan2(c.y - y - 1, c.x - x)
    rr = np.hypot(c.x - x, c.y - y - 1)
    veins = inner & (np.abs(np.sin(ang * 3 + rr * 0.35 - t * 2 * math.pi)) < 0.18)
    c.put(veins, KG['fire4'] if beat > 0.4 else KG['fire3'])
    core = heart_mask(c, x, y + 0.6, s * 0.42)
    c.put(core, KG['fire4'])
    c.put(heart_mask(c, x, y + 0.8, s * 0.2), KG['fire5'])
    c.put(m & c.disc(x - 3.4 * s, y - 2.6 * s, 1.2 * s), KG['fire3'])
    if beat > 0.9:
        c.put(m, K['white'], 0.3)
    g.add(m, LG['fire'], 0.6 + 0.8 * beat)
    g.add(c.disc(x, y, 11 * s), LG['ember'], 0.15 + 0.3 * beat)
    return m


def corazon_igneo_frame(f):
    """A power: at the start of each of her turns every enemy catches 1 Fuego. A heart of fire beats over its rune
    circle; on the beat three tongues of flame leap from it and each sigil catches a flame, which burns down."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    night_badlands(c, g, t, lava=0.7, moon=False)
    hx, hy = CI_HEART
    power_ring(c, g, hx, hy + 13, 13, 3.0, t, 0.75, col=KG['fire3'], light=LG['ember'])
    beat = {2: 1.0, 3: 0.45, 4: 0.8, 5: 0.25}.get(f, 0.0)
    fire_heart(c, g, hx, hy + math.sin(t * 2 * math.pi) * 1.0, t, beat)
    strike_ring(c, g, hx, hy, f - 2, KG['fire3'], LG['ember'], life=5, squash=1.0, start=10, step=4)
    strike_ring(c, g, hx, hy, f - 4, KG['fire2'], LG['ember'], life=4, squash=1.0, start=10, step=4)
    land = 10
    for i, (sx, sy) in enumerate(CI_SIGILS):
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=(f - land) if land <= f <= land + 2 else -99, r=4.8)
        a = f - 5
        if 0 <= a <= 4:                                             # a tongue of flame leaps to it
            u = ease_in_out((a + 1) / 5.0)

            def at(v):
                return lerp(hx, sx, v), lerp(hy - 2, sy - 9, v) - math.sin(v * math.pi) * (14 if i != 1 else 4)

            x, y = at(u)
            px, py = at(max(0.0, u - 0.3))
            comet(c, g, x, y, px, py, (KG['fire1'], KG['fire3'], KG['fire5']), LG['fire'], r=1.8)
        if land <= f <= 22:
            k = 1.0 if f <= 18 else 1 - (f - 18) / 5.0
            elem_pips(c, g, sx, sy - 9, 'fire', 1, t + i * 0.3, age=f - land, a=k)
        smoke(c, f, 19, sx, sy - 11, 3, 5, seed=1501 + i, spread=2)
        sparks(c, g, f, land, sx, sy - 9, 1505 + i, 6, (0.5, 1.4), 5, FIRE_SPARKS, LG['ember'], gravity=-0.05, gain=0.6)
    motes(c, g, t, 1509, 10, (4, 6, 84, 48), KG['fire4'], KG['fire3'], LG['ember'], rise=1.0, gain=0.45)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Furia
FU_SIGIL = (64.0, 42.0)
FU_GATE = (18.0, 11.0)
FU_HIT = 12


def blood_moor(c, g, t):
    """A moor under a sky gone red with her rage: torn clouds, a low ridge, a dark floor."""
    gradient_bg(c, KG['crim0'], K['night1'], K['vio0'], 0.5)
    for y, sp in ((7, 1), (15, -1)):
        off = (t * sp * 2 * 13) % 26
        band = (c.y >= y - 2) & (c.y <= y + 2 + np.sin((c.x + off) * 0.25) * 1.5)
        c.put(band, KG['crim1'], 0.45)
    twinkling_stars(c, g, t, 1601, 8, (30, 18, 86, 34))
    ridge = c.poly([(0, 46), (14, 42), (30, 45), (46, 40), (62, 44), (78, 41), (88, 43), (88, 64), (0, 64)])
    c.put(ridge, K['vio0'])
    c.put(ridge & ~shift(ridge, 0, 1), K['vio2'])
    c.put(c.rect(0, 52, AW - 1, AH - 1), KG['rock0'])
    c.put(c.rect(0, 52, AW - 1, 52), KG['rock2'])


def meteor(c, g, x, y, ux, uy, length, r, t):
    """A burning crimson stone diving along (ux, uy): a molten head and a tapering tail of fire behind it."""
    dx, dy = c.x - x, c.y - y
    along = -(dx * ux + dy * uy)
    across = np.abs(dx * uy - dy * ux)
    q = np.clip(along / length, 0, 1)
    w = (r + 0.6) * (1 - q) ** 0.8 + 0.5 * np.sin(along * 0.9 - t * 60) * (q > 0.1)
    tail = (along >= -0.5) & (along <= length) & (across <= w)
    lab = np.zeros((c.h, c.w), int)
    lab[tail] = 2
    lab[tail & (across <= w * 0.65) & (q < 0.7)] = 3
    lab[tail & (across <= w * 0.35) & (q < 0.45)] = 4
    lab[(lab == 0) & dilate(tail)] = 1
    paint_flame(c, g, lab, gain=1.2)
    head = c.disc(x, y, r)
    front = dx * ux + dy * uy
    c.put(outline_mask(head), KG['crim0'])
    c.put(head, KG['crim2'])
    c.put(head & (front > -r * 0.3), KG['crim3'])
    c.put(c.disc(x + ux * r * 0.3, y + uy * r * 0.3, r * 0.55), KG['crim5'])
    c.put(c.disc(x + ux * r * 0.4, y + uy * r * 0.4, r * 0.25), K['white'])
    c.put(head & (np.sin((dx - dy) * 1.3) > 0.85), KG['crim1'])
    g.add(c.disc(x, y, r * 2.0), LG['crimson'], 0.6)
    g.add(head, LG['fire'], 0.7)


def furia_frame(f):
    """20 damage: a crimson rune circle tears open in the sky, gathers her rage, and spits a burning stone that falls on
    the sigil; the blast floods the moor with red."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    blood_moor(c, g, t)
    sx, sy = FU_SIGIL
    gx, gy = FU_GATE
    age = f - FU_HIT
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    gate = 0.0 if f < 1 else min(1.0, f / 4.0) if f < 10 else max(0.0, 1 - (f - 9) / 4.0)
    if gate > 0:
        inside = (((c.x - gx) / 9) ** 2 + ((c.y - gy) / 3.6) ** 2) <= 1
        c.put(inside, KG['crim1'], 0.5 * gate)
        c.put(inside & (((c.x - gx) / 5) ** 2 + ((c.y - gy) / 2) ** 2 <= 1), KG['crim3'], 0.5 * gate * (f >= 6))
        g.add(inside, LG['crimson'], 0.4 * gate)
        power_ring(c, g, gx, gy, 10, 4.0, t, gate, col=KG['crim3'], light=LG['crimson'])
    if 2 <= f <= 7:
        converge(c, g, f, gx, gy, 2, 6, 1603, 10, 14, (KG['crim5'], KG['crim3']), LG['crimson'])
    path = {8: 0.08, 9: 0.3, 10: 0.58, 11: 0.86}
    if f in path:
        x0, y0, x1, y1 = gx + 2, gy + 2, sx - 1, sy - 2
        L_ = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L_, (y1 - y0) / L_
        u = path[f]
        meteor(c, g, lerp(x0, x1, u), lerp(y0, y1, u), ux, uy, 10 + u * 16, 4.6, t)
        if f >= 10:
            speed_lines(c, g, lerp(x0, x1, u) - ux * 10, lerp(y0, y1, u) - uy * 10, ux, uy, 1, 1605 + f, count=5, spread=6, length=(6, 12))
    if age == 0:
        c.put(c.rect(0, 0, AW - 1, AH - 1), KG['crim2'], 0.35)
        c.put(c.disc(sx, sy, 9), KG['crim4'], 0.7)
        c.put(c.disc(sx, sy, 5), K['white'])
        g.add(c.disc(sx, sy, 14), LG['crimson'], 1.5)
    elif age == 1:
        c.put(c.rect(0, 0, AW - 1, AH - 1), KG['crim1'], 0.2)
    if 0 <= age <= 4:
        star4(c, g, sx, sy, {0: 15, 1: 11, 2: 7, 3: 4, 4: 2}[age], core=K['white'], col=KG['crim5'], edge=KG['crim3'], light=LG['crimson'], gain=1.6)
    strike_ring(c, g, sx, sy, age, KG['crim4'], LG['crimson'], life=6, start=5, step=5)
    strike_ring(c, g, sx, sy, age - 1, KG['fire3'], LG['fire'], life=5, start=4, step=4)
    if 1 <= age <= 9:                                               # the crater glows and smokes
        k = 1 - age / 10
        cr = (((c.x - sx) / 9) ** 2 + ((c.y - 52) / 1.6) ** 2) <= 1
        c.put(cr, KG['lava2'], k)
        c.put(cr & (np.abs(c.x - sx) < 4), KG['fire3'], k)
        g.add(cr, LG['fire'], 0.6 * k)
    falling_sparks(c, g, f, FU_HIT, sx, sy, 1607, 18, (1.4, 3.4), 10, CRIM_SPARKS, LG['crimson'], 52, (0.1, 3.04))
    sparks(c, g, f, FU_HIT, sx, sy, 1609, 10, (0.8, 2.0), 7, FIRE_SPARKS, LG['ember'], gravity=0.1)
    smoke(c, f, FU_HIT + 2, sx, sy + 4, 6, 10, seed=1611, spread=6, big=1.3)
    motes(c, g, t, 1613, 7, (4, 8, 84, 48), KG['crim4'], KG['fire3'], LG['crimson'], gain=0.4)
    vignette(c, 0.72)
    if age in (0, 1):
        shake(c, g, 2 if age == 0 else -1, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Archimago
AM_SIGILS = ((16.0, 38.0), (44.0, 42.0), (72.0, 38.0))
AM_CROWN = (44.0, 14.0)
AM_KINDS = ('fire', 'water', 'earth', 'air')


def crown_spot(i, t):
    th = t * 2 * math.pi + i * math.pi / 2
    return AM_CROWN[0] + math.cos(th) * 14, AM_CROWN[1] + math.sin(th) * 3.6, math.sin(th)


def archimago_frame(f):
    """A power: her reactions strike every enemy. The four elements turn round her rune circlet like a crown; a stone
    falls from it on a wet sigil, the reaction bursts, and pink arcs carry it to the other two sigils, which burst too."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    gradient_bg(c, K['night0'], K['night1'], K['vio0'], 0.6)
    twinkling_stars(c, g, t, 1701, 14, (2, 2, 86, 34), avoid=(44, 14, 16))
    floor_slabs(c, 52, (K['vio0'], K['vio1'], K['vio2'], K['vio3']))
    power_ring(c, g, 44, 56, 36, 4.0, t, 0.6, col=KG['pink2'], light=LG['pink'], ticks=20)
    cx, cy = AM_CROWN
    spots = sorted(((crown_spot(i, t), kind) for i, kind in enumerate(AM_KINDS)), key=lambda s: s[0][2])
    circlet = ellipse_ring(c, cx, cy, 14, 3.6, 0.55)
    back = circlet & (c.y < cy)
    c.put(back, K['violet1'])
    for (x, y, depth), kind in spots:                               # the crown of elements, back ones first
        if depth < 0:
            elem_glyph(c, g, x, y, kind, s=0.8, a=0.7, gain=0.6, t=t)
    c.put(circlet & ~back, K['violet3'])
    c.put(circlet & ~back & (((c.x + t * 48) % 6) < 1.2), K['white'])
    g.add(circlet, L['violet'], 0.6)
    for (x, y, depth), kind in spots:
        if depth >= 0:
            elem_glyph(c, g, x, y, kind, s=1.0 + 0.2 * depth, gain=1.0, t=t)
    react, spread_at = 8, 11
    mx, my = AM_SIGILS[1]
    for i, (sx, sy) in enumerate(AM_SIGILS):
        hit = (f - react) if i == 1 else (f - spread_at)
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=hit if 0 <= hit <= 6 else -99, r=5.5)
    if f < react - 1:
        elem_glyph(c, g, mx - 4, my - 11, 'water', t=t)
    elif f >= 19:
        elem_glyph(c, g, mx - 4, my - 11, 'water', a=min(1.0, (f - 18) / 4.0), t=t)
    elem_comet(c, g, f, 3, cx, cy + 4, mx + 4, my - 11, 'earth', life=3)
    if f == 6:
        elem_pips(c, g, mx + 4, my - 11, 'earth', 1, t, age=0)
    reaction_burst(c, g, mx, my - 11, f - react + 1, 'water', 'earth')
    reaction_sparks(c, g, f, react, mx, my - 11, 1703)
    for j, (sx, sy) in enumerate((AM_SIGILS[0], AM_SIGILS[2])):     # the reaction leaps to the others
        a = f - (react + 1)
        if 0 <= a <= 1:
            bolt_lightning(c, g, mx, my - 11, sx, sy - 9, 1705 + j * 3 + a, a=1.0 - a * 0.4, branches=1,
                           pal=(KG['pink1'], KG['pink3'], KG['pink4']), light=LG['pink'])
        if f >= spread_at:
            reaction_burst(c, g, sx, sy - 9, f - spread_at + 1, 'water', 'earth', size=0.85)
        reaction_sparks(c, g, f, spread_at, sx, sy - 9, 1709 + j)
    motes(c, g, t, 1713, 8, (4, 8, 84, 48), KG['pink3'], K['violet3'], LG['pink'], gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Convergencia
CV_SIGIL = (44.0, 34.0)
CV_GATES = {'fire': (9.0, 9.0), 'water': (79.0, 9.0), 'earth': (9.0, 53.0), 'air': (79.0, 53.0)}
CV_ORDER = (('fire', 1), ('water', 5), ('earth', 11), ('air', 15))
CV_REACT = (9, 19)


def convergencia_frame(f):
    """2 Fuego, Agua, Tierra and Aire, in that order: from four elemental gates in the corners four orbs fly to the sigil
    one after another; water meets the fire in a reaction, air meets the earth in another."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    gradient_bg(c, K['night0'], K['night1'], K['night0'], 0.6)
    twinkling_stars(c, g, t, 1801, 16, (2, 2, 86, 62), avoid=(44, 34, 14))
    sx, sy = CV_SIGIL
    for kind, (x, y) in CV_GATES.items():                           # faint lines from each gate to the sigil
        ln = c.line(x, y, sx, sy) & (((c.x + c.y + t * 48) % 5) < 1)
        (_, d, m_, l_, b), light = ELEM[kind]
        c.put(ln, d, 0.6)
    power_ring(c, g, sx, sy, 12, 9, t, 0.5)
    for kind, born in CV_ORDER:                                     # the gates; each flares as its orb leaves
        x, y = CV_GATES[kind]
        (_, d, m_, l_, b), light = ELEM[kind]
        lit = 1.0 if f == born else 0.5 if f == born + 1 else 0.0
        ring = ellipse_ring(c, x, y, 6, 6, 0.6)
        c.put(c.disc(x, y, 5.5), K['night2'])
        c.put(ring, m_)
        c.put(ring & (((np.arctan2(c.y - y, c.x - x) / (2 * math.pi) * 6 + t * 4) % 1) < 0.4), l_)
        g.add(ring, light, 0.4 + lit)
        elem_glyph(c, g, x, y, kind, s=1.1 + 0.3 * lit, gain=1 + lit, t=t)
        if f == born:
            star4(c, g, x, y, 5, core=K['white'], col=b, edge=l_, light=light)
    hits = (CV_REACT[0] + 1, CV_REACT[1] + 1)
    past = [h for h in hits if h <= f]
    foe_sigil(c, g, sx, sy, t, hit=(f - past[-1]) if past else -99, r=7.0)
    slots = {'fire': -6, 'water': 6, 'earth': -6, 'air': 6}
    for kind, born in CV_ORDER:
        x0, y0 = CV_GATES[kind]
        elem_comet(c, g, f, born, x0, y0, sx + slots[kind], sy - 13, kind, life=3, arc=4.0)
        land = born + 3
        react = CV_REACT[0] if kind in ('fire', 'water') else CV_REACT[1]
        if land <= f < react:
            elem_pips(c, g, sx + slots[kind], sy - 13, kind, 2, t, age=(f - land) * 2, spacing=4, s=0.85)
    for react, (ka, kb) in zip(CV_REACT, (('fire', 'water'), ('earth', 'air'))):
        reaction_burst(c, g, sx, sy - 13, f - react, ka, kb, size=1.1)
        reaction_sparks(c, g, f, react + 1, sx, sy - 13, 1803 + react)
    smoke(c, f, CV_REACT[0] + 2, sx, sy - 14, 5, 7, seed=1807, spread=6, cols=(KG['aqua3'], KG['aqua4']))
    a = f - CV_REACT[1] - 1                                         # the sandstorm: grains whirl round the sigil
    if 0 <= a <= 4:
        for j in range(10):
            th = j / 10 * 2 * math.pi + a * 0.7
            r = 8 + a * 2.5
            m = c.pixel(sx + math.cos(th) * r, sy + math.sin(th) * r * 0.6)
            c.put(m, KG['clay4'] if j % 2 else KG['clay5'], 1 - a / 5)
            g.add(m, LG['clay'], 0.5 * (1 - a / 5))
    motes(c, g, t, 1809, 6, (4, 8, 84, 56), KG['pink3'], K['violet3'], LG['pink'], gain=0.3)
    vignette(c, 0.72)
    if f in hits:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Descarga
DE_ORB = (22.0, 28.0)
DE_SIGIL = (68.0, 30.0)
DE_HIT = 10


def storm_orb(c, g, x, y, f, t, charge):
    """A glass orb on a brass stand with a storm trapped inside: crackling arcs from the core to the glass, more and
    brighter as `charge` rises."""
    stand = c.poly([(x - 4, y + 12), (x + 4, y + 12), (x + 2, y + 7), (x - 2, y + 7)])
    foot = c.rect(int(x) - 6, int(y) + 12, int(x) + 6, int(y) + 13)
    c.put(outline_mask(stand | foot), K['ink'])
    c.put(stand | foot, KG['gold1'])
    c.put((stand | foot) & (c.x < x - 1), KG['gold2'])
    c.put(foot & (c.y < y + 12.5), KG['gold3'])
    r = 7.0
    glass = c.disc(x, y, r)
    c.put(outline_mask(glass), K['ink'])
    c.put(glass, K['night2'])
    c.put(glass & ~c.disc(x, y, r - 1.2), K['vio2'])
    g.add(glass, L['cyan'], 0.15 + 0.4 * charge)
    rng = np.random.default_rng(1901 + f)
    for i in range(2 + int(charge * 4)):
        th = rng.uniform(0, 2 * math.pi)
        pts = [(x, y)]
        for k in (0.4, 0.75, 1.0):
            jit = rng.uniform(-0.5, 0.5) if k < 1 else 0
            pts.append((x + math.cos(th + jit) * (r - 1.3) * k, y + math.sin(th + jit) * (r - 1.3) * k))
        arc = np.zeros((c.h, c.w), bool)
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            arc |= c.line(ax, ay, bx, by)
        c.put(arc, K['cyan3'] if i % 2 else K['cyan4'])
        g.add(arc, L['cyan'], 0.5 + 0.5 * charge)
    core = c.disc(x, y, 1.2 + charge)
    c.put(core, K['white'])
    g.add(c.disc(x, y, 3 + charge * 2), L['cyan'], 0.6 + charge)
    c.put(c.disc(x - 3, y - 3, 1.0), K['moon1'], 0.8)


def descarga_frame(f):
    """18 damage and draw 2: the storm trapped in her glass orb builds up crackling, then discharges in one thick bolt
    across the room into the sigil; two cards rise out of the orb's afterglow."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=0.5)
    ox, oy = DE_ORB
    sx, sy = DE_SIGIL
    age = f - DE_HIT
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    charge = min(1.0, f / 9.0) if f < DE_HIT else 0.15 if age <= 2 else min(0.4, (age - 2) / 10.0)
    if 3 <= f <= 9:
        converge(c, g, f, ox, oy, 3, 7, 1903, 10, 14, (K['cyan4'], K['violet3']), L['cyan'])
    storm_orb(c, g, ox, oy, f, t, charge)
    if 0 <= age <= 1:                                               # the discharge
        for k in range(2):
            bolt_lightning(c, g, ox + 6, oy, sx - 3, sy, 1905 + age * 2 + k, a=1.0 - age * 0.35, branches=2 - k)
        g.add(c.rect(0, 0, AW - 1, AH - 1), L['cyan'], 0.12 * (1 - age * 0.5))
    if age == 0:
        c.put(c.disc(sx, sy, 7), K['cyan3'], 0.6)
        c.put(c.disc(sx, sy, 3.5), K['white'])
    if 0 <= age <= 4:
        star4(c, g, sx, sy, {0: 13, 1: 9, 2: 6, 3: 3, 4: 2}[age], core=K['white'], col=K['cyan4'], edge=K['cyan3'], gain=1.5)
    strike_ring(c, g, sx, sy, age, K['cyan3'], L['cyan'], life=5)
    falling_sparks(c, g, f, DE_HIT, sx, sy, 1907, 14, (1.2, 3.0), 9, CYAN_SPARKS, L['cyan'], 52, (0.1, 3.04))
    smoke(c, f, DE_HIT + 2, sx, sy + 2, 4, 8, seed=1909, spread=3)
    rising_card(c, g, f, 13, ox - 7, oy - 4, oy - 18, life=8, seed=51)
    rising_card(c, g, f, 15, ox + 9, oy - 4, oy - 18, life=8, seed=52)
    motes(c, g, t, 1911, 7, (4, 8, 84, 48), K['cyan3'], K['violet3'], L['cyan'], gain=0.4)
    vignette(c, 0.72)
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Escudo Arcano
EA_C = (44.0, 52.0)
EA_R = 21.0


def escudo_arcano_frame(f):
    """14 block and draw 2: an arcane dome builds itself cell by cell over her rune circle, from the floor to the top,
    flashes whole, the ward settles in it and two cards rise inside; then it comes apart from the top down."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t, rune=1.0)
    cx, cy = EA_C
    hx, hy, n = hex_cells(c, cx, cy, 3.0)
    dd = np.hypot(c.x - cx, (c.y - cy) / 0.95)
    dome = (dd <= EA_R) & (c.y <= cy)
    elev = np.arctan2(np.maximum(cy - hy, 0), np.abs(hx - cx)) / (math.pi / 2)
    jit = ((np.round(hx * 7 + hy * 13)) % 3) * 0.35
    born = 2 + elev * 6 + jit
    die = 22 - elev * 4 + jit * 0.5
    on = dome & (f >= born) & (f < die)
    if on.any():
        fresh = on & (f - born < 1)
        edge = on & (n > 0.72)
        scan = 52 - frac(t * 2) * 26
        c.put(on, K['cyan1'], 0.3)
        c.put(edge, K['cyan2'])
        c.put(edge & (np.abs(hy - scan) < 2.0), K['cyan4'])
        c.put(on & (dd > EA_R - 1.2), K['cyan3'])
        c.put(fresh, K['cyan4'], 0.8)
        c.put(fresh & edge, K['white'])
        g.add(edge, L['cyan'], 0.45)
        g.add(fresh, L['cyan'], 0.8)
        g.add(on, L['blue'], 0.12)
        if f == 9:
            c.put(on, K['white'], 0.35)
            g.add(on, L['cyan'], 0.6)
    if f == 9:
        star4(c, g, cx, cy - EA_R * 0.95, 6, core=K['white'], col=K['cyan4'], edge=K['cyan3'])
    sparks(c, g, f, 20, cx, cy - 14, 2001, 12, (0.4, 1.4), 6, (K['cyan4'], K['cyan3'], K['cyan1']), L['cyan'], gravity=0.1, gain=0.6)
    ward_rings(c, g, cx, cy - 10, f - 9, size=11, life=10)
    rising_card(c, g, f, 12, cx - 7, cy - 6, cy - 24, life=8, seed=61)
    rising_card(c, g, f, 14, cx + 7, cy - 6, cy - 24, life=8, seed=62)
    motes(c, g, t, 2003, 7, (4, 8, 84, 48), K['cyan3'], K['violet3'], L['cyan'], gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Tormenta
TO_WARD = (22.0, 34.0)
TO_SIGIL = (66.0, 38.0)
TO_STRIKES = (10, 14)


def tormenta_frame(f):
    """16 damage and 12 block: in the storm a whirl of wind closes round her ward on the left while two bolts of
    lightning fall on the sigil on the right."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    s1, s2 = TO_STRIKES
    flash = {s1: 1.0, s1 + 1: 0.5, s2: 0.8, s2 + 1: 0.4}.get(f, 0.12 if f in (3, 6) else 0.0)
    storm_sky(c, g, t, flash, low=40)
    c.put(c.rect(0, 52, AW - 1, AH - 1), K['vio0'])
    c.put(c.rect(0, 52, AW - 1, 52), K['vio2'])
    wx, wy = TO_WARD
    sx, sy = TO_SIGIL
    if 1 <= f <= 6:                                                 # the wind spins in round the ward
        k = (f - 1) / 5.0
        r = 20 * (1 - k) + 9
        for j in range(3):
            th = t * 2 * math.pi * 4 + j * 2.1
            sw = swirl_mask(c, wx + math.cos(th) * r, wy + math.sin(th) * r * 0.6, 2.8, t * 4 + j * 0.3)
            c.put(sw, KG['air3'])
            g.add(sw, LG['air'], 0.6)
    if 5 <= f <= 19:                                                # the wind ring holds round the ward
        k = min(1.0, (f - 4) / 2.0) * (1.0 if f <= 16 else (20 - f) / 4.0)
        ring = ellipse_ring(c, wx, wy, 14, 9, 0.6)
        dash = ((np.arctan2(c.y - wy, c.x - wx) / (2 * math.pi) * 5 - t * 8) % 1) < 0.45
        c.put(ring & dash, KG['air3'], k)
        c.put(ring & ~dash, KG['air1'], 0.6 * k)
        g.add(ring & dash, LG['air'], 0.5 * k)
    ward_rings(c, g, wx, wy, f - 6, size=12, life=12)
    if f == 6:
        star4(c, g, wx, wy - 15, 4, core=K['white'], col=K['cyan3'], edge=K['cyan2'])
    past = [s for s in TO_STRIKES if s <= f]
    foe_sigil(c, g, sx, sy, t, hit=(f - past[-1]) if past else -99, r=6.5)
    if 7 <= f <= 9:
        converge(c, g, f, sx, 6, 7, 3, 2101, 8, 12, (K['cyan4'], K['cyan2']), L['cyan'])
    for j, s in enumerate(TO_STRIKES):
        age = f - s
        if 0 <= age <= 1:
            bolt_lightning(c, g, sx - 5 + j * 8, 0, sx, sy, 2103 + j * 5 + age, a=1.0 - age * 0.35, branches=2)
        if age == 0:
            c.put(c.disc(sx, sy, 7), K['cyan3'], 0.6)
            c.put(c.disc(sx, sy, 3.5), K['white'])
            g.add(c.disc(sx, sy, 10), L['cyan'], 1.2)
        if 0 <= age <= 3:
            star4(c, g, sx, sy, {0: 12, 1: 8, 2: 5, 3: 2}[age], core=K['white'], col=K['cyan4'], edge=K['cyan3'], gain=1.4)
        strike_ring(c, g, sx, sy, age, K['cyan3'], L['cyan'], life=4, squash=1.3)
        falling_sparks(c, g, f, s, sx, sy, 2107 + j, 10, (1.2, 3.0), 8, CYAN_SPARKS, L['cyan'], 52, (0.0, 3.14))
    smoke(c, f, s2 + 2, sx, sy + 4, 4, 8, seed=2111, spread=3)
    rain(c, g, t, 2113, count=36)
    vignette(c, 0.72)
    if f in TO_STRIKES:
        shake(c, g, 0, 1)
    return c, g


ILLUSTRATIONS = {
    'archimago': archimago_frame,
    'avalancha': avalancha_frame,
    'catalizador': catalizador_frame,
    'combustion': combustion_frame,
    'convergencia': convergencia_frame,
    'corazon_igneo': corazon_igneo_frame,
    'descarga': descarga_frame,
    'escudo_arcano': escudo_arcano_frame,
    'furia': furia_frame,
    'tormenta': tormenta_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
