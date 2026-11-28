"""Animated pixel-art illustrations for the status cards and tokens that combat puts in the deck (Espora, Herida,
Moho, Daga Oculta), 88x64, 24 frames at 12 fps, seamless loop. Same technique as the rest of the card art
(docs/art-style.md): no figure, each picture is what the card does to her, drawn whole on every frame.
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, vignette, star4, motes, outline_mask
from mage_art import sparks
from warrior_art import shake, falling_sparks
from rogue_pool_art import centred_dagger, speed_lines, mana_drop
from rogue_pool_art_2 import swamp, V_TARGET
from rogue_pool_art_3 import card_rot
from rogue_pool_art_4 import attic, hidden_card
from rogue_pool_art_5 import cellar
from warrior_pool_art import foe_sigil, war_tent, drip
from mage_pool_art import KG, LG, lerp, smoke, spend, tear_mask
from mage_pool_art_4 import strike_ring

POISON_SPARKS = (KG['pois4'], KG['pois3'], KG['pois1'])
CYAN_SPARKS = (K['white'], K['cyan3'], K['cyan1'])
MOLD = (hexc('#1e2414'), hexc('#3c4a24'), hexc('#6a7a36'), hexc('#a4b052'))
DRY = (hexc('#1c1816'), hexc('#3a322c'), hexc('#5e5248'), hexc('#857766'))


# ---------------------------------------------------------------------------------------- Daga Oculta
DO_CARD = (22.0, 36.0)
DO_SIGILS = ((52.0, 16.0), (72.0, 30.0), (52.0, 42.0))
DO_TARGET = 1
DO_HOPS = {4: 0, 5: 2, 6: 0, 7: 1, 8: 1}
DO_FLY = (9, 10, 11)
DO_HIT = 12


def reticle(c, g, x, y, r, col, light, a=1.0):
    """Four corner brackets round a target."""
    m = np.zeros((AH, AW), bool)
    for sx_ in (-1, 1):
        for sy_ in (-1, 1):
            cx, cy = x + sx_ * r, y + sy_ * r
            m |= c.line(cx, cy, cx - sx_ * 3, cy) | c.line(cx, cy, cx, cy - sy_ * 3)
    c.put(m, col, a)
    g.add(m, light, 0.6 * a)


def daga_oculta_frame(f):
    """When drawn it hits a random enemy for 4: the card flips up out of the deck, its mark flickers from sigil to sigil,
    it turns into her dagger and the dagger flies into the one it chose."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    attic(c, g, t)
    for i, (sx, sy) in enumerate(DO_SIGILS):
        hit = f - DO_HIT if i == DO_TARGET and f >= DO_HIT else -99
        foe_sigil(c, g, sx, sy, t + i * 0.3, hit=hit, r=5.5)
    cx, cy = DO_CARD
    if f <= 6:                                                      # drawn: it flips up from below
        u = ease_out((f + 1) / 7.0)
        hidden_card(c, g, cx, lerp(62, cy, u), math.cos(f * 0.9) if f < 6 else 1.0, glow=0.6)
    elif f == 7:
        hidden_card(c, g, cx, cy, 1.0, glow=1.6)
        star4(c, g, cx, cy - 8, 4, core=K['white'], col=K['violet3'], edge=K['violet2'], light=L['violet'])
    if f in DO_HOPS:
        sx, sy = DO_SIGILS[DO_HOPS[f]]
        lock = f == 8
        reticle(c, g, sx, sy, 8 if not lock else 7, K['white'] if lock else KG['crim4'], LG['crimson'])
    tx, ty = DO_SIGILS[DO_TARGET]
    ang = math.atan2(ty - cy, tx - cx)
    if f == 8:                                                      # the card becomes the dagger
        centred_dagger(c, g, cx, cy, ang, 0.5, t * 2, rune_gain=1.8)
        star4(c, g, cx, cy, 6, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
    elif f in DO_FLY:
        u = ease_in_out((f - DO_FLY[0] + 1) / (len(DO_FLY) + 0.6))
        x, y = lerp(cx, tx - 6, u), lerp(cy, ty, u)
        centred_dagger(c, g, x, y, ang, 0.5, t * 2, ghost=None, rune_gain=1.4)
        speed_lines(c, g, x - math.cos(ang) * 10, y - math.sin(ang) * 10, math.cos(ang), math.sin(ang), 1, 3503 + f,
                    count=5, spread=5, length=(6, 12))
    sparks(c, g, f, 8, cx, cy, 3505, 8, (0.5, 1.2), 5, (K['violet4'], K['violet3'], K['violet1']), L['violet'], gravity=0.05)
    age = f - DO_HIT
    if 0 <= age <= 3:
        star4(c, g, tx - 3, ty, {0: 10, 1: 7, 2: 4, 3: 2}[age], core=K['white'], col=K['cyan4'], edge=K['cyan3'], gain=1.3)
    strike_ring(c, g, tx, ty, age, K['cyan3'], L['cyan'], life=4)
    falling_sparks(c, g, f, DO_HIT, tx - 3, ty, 3507, 10, (1.0, 2.6), 8, CYAN_SPARKS, L['cyan'], 54, (0.0, 3.14))
    motes(c, g, t, 3509, 6, (4, 6, 84, 50), K['violet3'], K['cyan3'], L['violet'], gain=0.4)
    vignette(c, 0.72)
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Espora
ES_X, ES_BASE = V_TARGET[0] - 2, 47.0
ES_PUFF = 6
ES_DROPS = ((10, 44.0), (12, 52.0), (14, 36.0))


def puffball(c, g, x, base, swell=0.0):
    """A swollen toadstool on the swamp mound: a pale stem and a violet cap with glowing green spots; `swell` puffs
    the cap up (negative after it bursts)."""
    sy = base - 8
    stem = (np.abs(c.x - x) <= 1.8 + (c.y - sy) * 0.12) & (c.y >= sy) & (c.y <= base)
    rx, ry = 7.5 * (1 + 0.15 * swell), 4.6 * (1 + 0.22 * swell)
    cy = sy - 1.5
    cap = ((((c.x - x) / rx) ** 2 + ((c.y - cy) / ry) ** 2) <= 1) & (c.y <= cy + 1.5)
    m = stem | cap
    c.put(outline_mask(m), K['ink'])
    c.put(stem, KG['linen1'])
    c.put(stem & (c.x < x), KG['linen2'])
    c.put(cap, K['violet1'])
    c.put(cap & (c.y < cy - ry * 0.3), K['violet2'])
    c.put(cap & (c.y < cy - ry * 0.6) & (c.x < x), K['violet3'])
    c.put(cap & (c.y > cy + 0.5), K['violet0'])
    spots = np.zeros((AH, AW), bool)
    for dx, dy in ((-4, -1), (-1, -3), (3, -2), (5, 0), (1, 0)):
        spots |= c.disc(x + dx * (1 + 0.15 * swell), cy + dy * (1 + 0.2 * swell), 0.9)
    spots &= cap
    c.put(spots, KG['pois3'])
    g.add(spots, LG['heal'], 0.5 + 0.4 * max(0.0, swell))
    return m


def espora_frame(f):
    """Exhausted; if it stays in her hand to the end of the turn she takes 3 Veneno. A toadstool on the swamp swells
    and bursts in a cloud of glowing spores; the cloud drifts and drips three drops of poison into the water."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    swamp(c, g, t)
    if f < ES_PUFF:
        swell = f / (ES_PUFF - 1)
    elif f <= 16:
        swell = lerp(-0.3, 0.0, (f - ES_PUFF) / 10.0)
    else:
        swell = 0.0
    puffball(c, g, ES_X, ES_BASE, swell)
    cap_y = ES_BASE - 10
    if f == ES_PUFF:
        star4(c, g, ES_X, cap_y - 3, 6, core=KG['pois4'], col=KG['pois3'], edge=KG['pois2'], light=LG['heal'], gain=1.2)
    smoke(c, f, ES_PUFF, ES_X - 2, cap_y - 2, 9, 14, seed=3601, spread=6, rise=1.2, big=1.5, cols=(KG['pois1'], KG['pois2']))
    sparks(c, g, f, ES_PUFF, ES_X, cap_y - 2, 3603, 16, (0.4, 1.3), 12, POISON_SPARKS, LG['heal'], gravity=-0.02, spread=(1.0, 3.0))
    for i, (born, x) in enumerate(ES_DROPS):                        # three drops of poison fall out of the cloud
        a = f - born
        if 0 <= a <= 1:
            m = tear_mask(c, x, 20 + a, 1.2 + 0.4 * a, 2.0)
        elif 2 <= a <= 4:
            m = tear_mask(c, x, 20 + 1 + (a - 1) ** 2 * 6.5, 1.6, 2.6)
        else:
            m = None
        if m is not None:
            c.put(outline_mask(m), KG['pois0'])
            c.put(m, KG['pois2'])
            c.put(m & (c.x < x), KG['pois3'])
            g.add(m, LG['heal'], 0.7)
        splash_at = born + 5
        if f == splash_at:
            c.put(c.line(x - 3, 50, x + 3, 50), KG['pois3'])
            g.add(c.line(x - 3, 50, x + 3, 50), LG['heal'], 0.6)
        sparks(c, g, f, splash_at, x, 50, 3605 + i, 6, (0.6, 1.4), 4, POISON_SPARKS, LG['heal'], gravity=0.2, spread=(0.4, 2.7), gain=0.6)
    if 5 <= f <= 22:                                                # a green sheen spreading on the water
        k = min(1.0, (f - 4) / 6.0) * (1.0 if f <= 18 else (23 - f) / 5.0)
        sheen = (((c.x - 44) / 20) ** 2 + ((c.y - 54) / 3) ** 2 <= 1) & (c.y >= 50) & (((c.x + c.y * 3 + f) % 5) < 1)
        c.put(sheen, KG['pois1'], k)
        g.add(sheen, LG['heal'], 0.2 * k)
    motes(c, g, t, 3609, 8, (4, 8, 84, 48), KG['pois3'], KG['pois2'], LG['heal'], rise=0.5, gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Herida
HE_CARD = (44.0, 29.0)
HE_GASH = ((36.0, 20.0), (40.0, 25.0), (38.0, 28.0), (45.0, 32.0), (43.0, 35.0), (51.0, 39.0))


def gash_mask(c, pts, w):
    """A jagged cut along `pts`, widest in its middle and closing to a point at both ends."""
    best = np.full((AH, AW), 99.0)
    along = np.zeros((AH, AW))
    total = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
    run = 0.0
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L_ = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / L_, (by - ay) / L_
        p = np.clip((c.x - ax) * ux + (c.y - ay) * uy, 0, L_)
        d = np.hypot(c.x - (ax + ux * p), c.y - (ay + uy * p))
        closer = d < best
        best = np.where(closer, d, best)
        along = np.where(closer, (run + p) / total, along)
        run += L_
    return best <= w * np.sin(np.clip(along, 0, 1) * math.pi) ** 0.6 + 0.2


def herida_frame(f):
    """Unplayable; it only takes room in her hand. A wounded card lies in the tent, dull and useless: a raw gash
    across its face throbs and slowly bleeds."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    war_tent(c, g, t)
    x, y = HE_CARD
    card = card_rot(c, g, x, y, 0.08, size=2.3, face=True)
    c.put(card, K['night1'], 0.3, mode='blend')
    beat = max(0.0, math.cos(t * 2 * math.pi * 2)) ** 6
    stain = card & c.disc(44, 31, 8 + 1.0 * beat) & ~gash_mask(c, HE_GASH, 3.6)
    c.put(stain, KG['crim1'], 0.35)
    outer = gash_mask(c, HE_GASH, 2.6)
    inner = gash_mask(c, HE_GASH, 1.5)
    c.put(outer, KG['crim0'])
    c.put(outer & ~inner, KG['crim3'])
    c.put(inner, KG['crim1'])
    c.put(inner & gash_mask(c, HE_GASH, 0.6), KG['crim0'])
    c.put(outer & ~inner & (c.x + c.y < 64), KG['crim4'], 0.6 + 0.4 * beat)
    g.add(outer, LG['crimson'], 0.35 + 0.7 * beat)
    drip(c, g, f, 3, 50, 39, 54, fall=3, s=0.9, swell=4, seed=3701)
    drip(c, g, f, 14, 42, 34, 54, fall=4, s=0.8, swell=4, seed=3703)
    pool = (((c.x - 47) / 6) ** 2 + ((c.y - 55) / 1.4) ** 2) <= 1
    c.put(pool, KG['crim1'], 0.8)
    c.put(pool & (c.x < 45) & (c.y < 55), KG['crim2'], 0.7)
    motes(c, g, t, 3705, 4, (4, 8, 84, 48), KG['crim3'], K['moon1'], LG['crimson'], gain=0.25)
    vignette(c, 0.75)
    return c, g


# ---------------------------------------------------------------------------------------- Moho
MO_C = (44.0, 32.0)
MO_SIZE = 2.4
MO_LOST = 10
MO_DRY = 14
MO_BACK = 20


def moho_frame(f):
    """Unplayable; when drawn she loses 1 mana, and it fades at the end of the turn. Grey-green mould creeps over her
    mana crystal and smothers its light until a last blue spark escapes; then the mould dries, crumbles and is gone,
    and the crystal lights again."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    cellar(c, g, t)
    x, y = MO_C
    dx, dy = c.x - x, c.y - y
    gem = np.abs(dx) / (2.6 * MO_SIZE) + np.abs(dy) / (4.2 * MO_SIZE) <= 1.0
    if f < MO_LOST or f >= MO_BACK + 1:
        gain = 1.0 if f < 5 or f > MO_BACK else max(0.05, 1 - (f - 4) / 6.0)
        mana_drop(c, g, x, y, MO_SIZE, gain=gain)
        if 5 <= f < MO_LOST:
            c.put(gem, K['night0'], 0.6 * (f - 4) / 6.0)
    else:                                                           # spent: a dark crystal
        c.put(outline_mask(gem), K['ink'])
        c.put(gem, KG['mana0'])
        c.put(gem & ~erode(gem), KG['mana1'], 0.7)
        if f == MO_BACK:
            mana_drop(c, g, x, y, MO_SIZE, gain=1.6)
            star4(c, g, x, y - 4, 5, core=K['white'], col=KG['mana3'], edge=KG['mana2'], light=LG['mana'])
    spend(c, g, f, MO_LOST, x, y - 6, seed=3801)
    # the mould: a fuzzy patch spreading from the lower left, then drying up and shrinking away
    if 2 <= f < MO_DRY:
        p = min(1.0, (f - 1) / 8.0)
    elif MO_DRY <= f < MO_BACK:
        p = 1 - (f - MO_DRY + 1) / (MO_BACK - MO_DRY)
    else:
        p = 0.0
    if p > 0:
        noise = (np.sin(c.x * 1.3 + c.y * 0.7) * np.sin(c.y * 1.1 - c.x * 0.4)
                 + 0.5 * np.sin(c.x * 2.7 + 1.0) * np.sin(c.y * 2.3))
        front = (-dx + dy) / 18.0 + 0.3 * noise
        zone = dilate(gem) & (front > 1 - 2.2 * p)
        dry = f >= MO_DRY
        pal = DRY if dry else MOLD
        c.put(outline_mask(zone) & ~gem & (((c.x * 3 + c.y * 5) % 4) < 2), pal[1], 0.7)
        c.put(zone, pal[1])
        c.put(zone & (noise > 0.35), pal[2])
        c.put(zone & (noise > 0.9), pal[3])
        c.put(zone & (noise < -0.6), pal[0])
        if not dry:
            g.add(zone & (noise > 0.9), LG['heal'], 0.25)
    if MO_DRY <= f < MO_BACK + 2:                                   # it crumbles
        sparks(c, g, f, MO_DRY, x - 3, y + 4, 3803, 12, (0.3, 0.9), 7, (DRY[3], DRY[2], DRY[1]), L['warm'], gravity=0.25,
               spread=(0.6, 2.6), gain=0.1)
        smoke(c, f, MO_DRY + 1, x, y + 4, 5, 7, seed=3805, spread=6, rise=0.6, cols=(DRY[1], DRY[2]))
    motes(c, g, t, 3807, 6, (4, 8, 84, 48), MOLD[3], KG['mana2'], LG['heal'], rise=0.4, gain=0.25)
    vignette(c, 0.72)
    return c, g


ILLUSTRATIONS = {
    'daga_oculta': daga_oculta_frame,
    'espora': espora_frame,
    'herida': herida_frame,
    'moho': moho_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
