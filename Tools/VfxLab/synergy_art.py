"""Animated pixel-art illustrations for the Unity cards made for combos (Domain SynergyContent; 88x64, 24 frames at
12 fps, seamless loop). Same technique and vocabulary as the heroes' loot (docs/art-style.md): no figure, each picture
is the action drawn whole on every frame; damage lands on an enemy's crimson sigil, her life is the crystal heart,
elements are their glyphs, a draw is a card flipping up, poison is green bubbles.
  herida_que_no_cierra  Herida que no Cierra (pierdes 2 de vida, roba 1; Furia: vuelve a tu mano): a gashed card bleeds
                        two drops into her heart and a card flips up; with the blood aura the gashed card loops round
                        and comes back to its place.
  vaiven                Vaivén (inflige 3; aplica el elemento que reacciona; Reacción: roba 1): a pendulum of runes
                        swings over the sigil; its bob is Fire on the way left and Water on the way back, and each pass
                        sets off a reaction (and a card) with the element the sigil holds, which keeps the other one.
  toxina_madura         Toxina Madura (aplica tanto Veneno como ya tenga): a flask tips one ripe drop onto a poisoned
                        sigil and every bubble round it splits in two.
  contagio              Contagio (3 de Veneno; copia su Veneno a otro enemigo): a drop poisons one sigil and a green
                        tendril carries the poison over to a second sigil.
  desenvainar           Desenvainar (roba 2; cada Daga Oculta robada roba otra): cards flip up off the deck one after
                        another; each hidden dagger flies at the sigil and flips the next card, until a plain card ends
                        the chain.
  soborno               Soborno (3 + 1 por cada 100 de oro; ganas 2 de oro): a heavy gold coin leaps out of her purse
                        into the sigil and two small coins bounce back into the purse.
  bano_de_oro           Baño de Oro (la carta más cara se vuelve dorada este combate): a crucible pours molten gold over a
                        card, it shines and rises golden to the hand; a plain card takes its place.
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, vignette, star4, motes, outline_mask
from mage_art import sparks, ellipse_ring
from warrior_art import shake
from rogue_pool_art import dagger, purse, speed_lines, tavern, dir_of
from rogue_pool_art_2 import paint_card, card_mask, flask, swamp, K2, L2
from rogue_pool_art_3 import rising_card, card_table, misty_clearing
from warrior_pool_art import foe_sigil, drip, life_heart, blood_aura, blood_crypt, KW, LW
from warrior_pool_art_2 import forge_night
from mage_pool_art import KG, LG, lerp, elem_pips, elem_orb, reaction_burst, reaction_sparks, arcane_hall, smoke

GOLD_SPARKS = (KG['gold3'], KG['gold2'], KG['gold1'])
POISON_SPARKS = (KG['pois4'], KG['pois3'], KG['pois1'])
CRIM_SPARKS = (KG['crim5'], KG['crim3'], KG['crim1'])
VIOLET_SPARKS = (K['violet4'], K['violet3'], K['violet1'])


def since(f, hits):
    """Frames since the latest of `hits` (wrapping round the loop), -99 if none is within 12 frames."""
    best = -99
    for h in hits:
        a = (f - h) % FRAMES
        if a <= 12 and (best < 0 or a < best):
            best = a
    return best


def bubbles(c, g, x, y, t, n, seed, radius=9.0, a=1.0, split=None, big=1.0):
    """Poison bubbles rising round a poisoned sigil: n of them on a ring, each bobbing up and popping on its own phase.
    split = (age, from_n): the last n - from_n bubbles are being born out of the first ones (they slide out)."""
    rng = np.random.default_rng(seed)
    phases = rng.uniform(0, 1, 16)
    sizes = rng.uniform(1.0, 1.8, 16)
    for i in range(n):
        ang = -math.pi / 2 + (i + 0.5) / max(n, 1) * 2 * math.pi + 0.3
        rr = radius
        bx, by = x + math.cos(ang) * rr, y + math.sin(ang) * rr * 0.8
        if split is not None and i >= split[1]:
            src = i - split[1]
            sang = -math.pi / 2 + (src + 0.5) / max(split[1], 1) * 2 * math.pi + 0.3
            sx, sy = x + math.cos(sang) * rr, y + math.sin(sang) * rr * 0.8
            k = ease_out(min(1.0, split[0] / 3.0))
            bx, by = lerp(sx, bx, k), lerp(sy, by, k)
        u = (t * 2 + phases[i]) % 1.0
        by -= u * 3
        r = sizes[i] * big * (0.8 + 0.4 * math.sin(u * math.pi))
        m = c.disc(bx, by, r)
        c.put(outline_mask(m), KG['pois0'], a)
        c.put(m, KG['pois2'], a)
        c.put(m & (c.x < bx) & (c.y < by), KG['pois3'], a)
        c.put(c.pixel(bx - r * 0.4, by - r * 0.4), KG['pois4'], a)
        g.add(m, L2['poison'], 0.5 * a)


def poison_glow(c, g, x, y, r, k):
    """The green tint of a poisoned sigil."""
    if k <= 0:
        return
    m = c.disc(x, y, r)
    c.put(m & ~c.disc(x, y, r - 1.2), KG['pois2'], 0.55 * k)
    g.add(c.disc(x, y, r + 2), L2['poison'], 0.35 * k)


def ripe_flask(c, g, x, y, ang, s=1.7, t=0.0):
    """A round flask of ripe poison (rogue_pool_art_2.flask, bigger), rotated by `ang`; bubbles rise in the liquid."""
    ux, uy = math.cos(ang), math.sin(ang)
    dx, dy = c.x - x, c.y - y
    lx = (dx * ux + dy * uy) / s
    ly = (-dx * uy + dy * ux) / s
    body = np.hypot(lx, ly - 0.8) <= 3.6
    neck = (np.abs(lx) <= 1.1) & (ly < -2.2) & (ly >= -5.2)
    lip = (np.abs(lx) <= 1.6) & (ly < -5.2) & (ly >= -6.0)
    m = body | neck | lip
    c.put(outline_mask(m), K['ink'])
    c.put(body | neck | lip, K2['glass1'])
    level = -0.6 + 0.8 * math.sin(t * 2 * math.pi)
    liquid = body & (ly > level)
    c.put(liquid, K2['pois2'])
    c.put(liquid & (ly < level + 1.0), K2['pois3'])
    c.put(liquid & (lx > 1.8), KG['pois1'])
    for i in range(3):                                              # bubbles in the liquid
        u = (t * 3 + i / 3.0) % 1.0
        bl, bv = (i - 1) * 1.6, 3.5 - u * 4.0
        bm = c.pixel(x + s * (bl * ux - bv * uy), y + s * (bl * uy + bv * ux))
        c.put(bm & liquid, KG['pois4'])
    c.put(body & (np.hypot(lx + 1.5, ly + 0.4) < 0.9), K2['glass2'])
    c.put(lip, K2['glass2'])
    g.add(liquid, L2['poison'], 0.5)
    return x + 6.0 * s * uy, y - 6.0 * s * ux                       # the mouth of the neck


def gashed_card(c, g, x, y, wscale=1.0, size=1.5, alpha=1.0, bleed=0.0):
    """A card with a cut across its back that pulses with her blood."""
    m = paint_card(c, g, x, y, wscale, alpha=alpha, glow=0.2, size=size)
    if abs(wscale) > 0.45:
        hw = 4.5 * size * abs(wscale)
        gash = c.line(x - hw * 0.7, y - 3.5 * size, x + hw * 0.7, y + 3.0 * size) & erode(m)
        c.put(dilate(gash) & erode(m), KW['crim1'], alpha)
        c.put(gash, KW['crim3'] if bleed < 0.5 else KW['crim4'], alpha)
        g.add(gash, LW['crimson'], (0.4 + 0.6 * bleed) * alpha)
    return m


# ---------------------------------------------------------------------------------------- Herida que no Cierra
HQ_CARD = (44.0, 15.0)
HQ_HEART = (44.0, 47.0)
HQ_DROPS = (2, 6)            # born frames of the two drops (they land 5 frames later)
HQ_LOOP = (13, 20)           # the card's loop back to the hand


def herida_que_no_cierra_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    blood_crypt(c, g, t)
    hx, hy = HQ_HEART
    land = [b + 5 for b in HQ_DROPS]
    hit = since(f, land)
    fill = 0.86
    for i, l in enumerate(land):
        if f >= l:
            fill -= 0.09
    if f >= 17:
        fill = lerp(0.68, 0.86, ease_in_out(min(1.0, (f - 16) / 7.0)))
    life_heart(c, g, hx, hy, s=1.25, fill=fill, crack=1.0 if 0 <= hit <= 5 else 0.0, flash=0.6 if hit == 0 else 0.0,
               beat=1.0 if hit in (0, 1) else 0.5 * max(0.0, math.sin(t * 4 * math.pi)))
    for i, b in enumerate(HQ_DROPS):
        drip(c, g, f, b, HQ_CARD[0], HQ_CARD[1] + 11, hy - 7, fall=3, s=1.0, swell=2, seed=11 + i)
    cx, cy = HQ_CARD
    a0, a1 = HQ_LOOP
    wscale, alpha = 1.0, 1.0
    if a0 <= f <= a1:                                               # Furia: it goes round and comes back
        u = (f - a0) / (a1 - a0)
        x, y = cx + 14 * math.sin(ease_in_out(u) * 2 * math.pi), cy + 8 - 8 * math.cos(ease_in_out(u) * 2 * math.pi)
        for k in range(1, 9):                                       # crimson trail of drops behind it
            uu = ease_in_out(u) - k * 0.035
            if uu <= 0.01:
                break
            tx, ty = cx + 14 * math.sin(uu * 2 * math.pi), cy + 8 - 8 * math.cos(uu * 2 * math.pi)
            tm = c.disc(tx, ty + 6, 1.3 - k * 0.1) if k % 2 else c.pixel(tx, ty + 6)
            c.put(tm, KW['crim4'] if k < 4 else KW['crim3'], 1.0 - k * 0.09)
            g.add(tm, LW['crimson'], 0.7 - k * 0.07)
        wscale = math.cos(u * 2 * math.pi)
    else:
        x, y = cx, cy + math.sin(t * 2 * math.pi) * 0.8
    m = gashed_card(c, g, x, y, wscale if abs(wscale) > 0.2 else 0.2, bleed=1.0 if f in HQ_DROPS or (a0 - 2 <= f <= a1) else 0.3)
    if a0 - 3 <= f <= a1 + 1:
        blood_aura(c, g, m, 1.0 if a0 <= f <= a1 else 0.5, t)
    if f == a1 + 1:
        star4(c, g, cx, cy - 10, 4, core=K['white'], col=KW['crim5'], edge=KW['crim4'], light=LW['crimson'], gain=1.3)
    rising_card(c, g, f, land[0] + 1, 72, 52, 30, life=7, seed=3)    # Roba 1
    motes(c, g, t, 4101, 6, (4, 8, 84, 48), KW['crim4'], K['violet3'], LW['crimson'], gain=0.35)
    vignette(c, 0.72)
    if hit == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Vaivén
VV_PIVOT = (44.0, 3.0)
VV_LEN = 30.0
VV_AMP = 1.0                # radians either side
VV_HITS = (6, 18)


def vv_angle(f):
    """Pendulum angle (0 = straight down, + = to the right): right end at 0, down at 6, left end at 12, down at 18."""
    return VV_AMP * math.cos(f / FRAMES * 2 * math.pi)


def vaiven_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arcane_hall(c, g, t)
    px, py = VV_PIVOT
    sx, sy = px, py + VV_LEN + 1
    hit = since(f, VV_HITS)
    foe_sigil(c, g, sx, sy, t, hit=hit, r=6.5)
    held = 'water' if f < VV_HITS[0] or f >= VV_HITS[1] else 'fire'      # what the sigil keeps after each pass
    bob = 'fire' if f < 12 else 'water'
    if hit != 0:
        elem_pips(c, g, sx, sy - 11, held, 1, t, age=since(f, VV_HITS) - 1 if 1 <= hit <= 2 else 99)
    if 0 <= hit <= 8:
        prev = 'water' if held == 'fire' else 'fire'
        reaction_burst(c, g, sx, sy, hit, prev, held, size=1.0)
        reaction_sparks(c, g, f, VV_HITS[0] if f < 12 else VV_HITS[1], sx, sy, 4201 + (0 if f < 12 else 7))
        if 1 <= hit <= 6:
            smoke(c, f, (VV_HITS[0] if f < 12 else VV_HITS[1]) + 1, sx, sy - 2, count=4, life=6, seed=4203, spread=4.0,
                  cols=(KG['smoke2'], KG['smoke3']))
    th = vv_angle(f)
    bx, by = px + math.sin(th) * VV_LEN, py + math.cos(th) * VV_LEN
    for k in range(1, 7):                                           # the rod: a line of rune dots
        rx, ry = px + math.sin(th) * VV_LEN * k / 7, py + math.cos(th) * VV_LEN * k / 7
        m = c.pixel(rx, ry)
        c.put(m, K['cyan2'] if k % 2 else K['violet2'])
        g.add(m, L['cyan'] if k % 2 else L['violet'], 0.5)
    ring = ellipse_ring(c, px, py, 3.0, 1.6, 0.6)
    c.put(ring, K['cyan2']); g.add(ring, L['cyan'], 0.6)
    vel = -math.sin(f / FRAMES * 2 * math.pi)                       # sign of the swing (+ = moving right)
    for k in range(1, 4):                                           # trail
        th2 = vv_angle(f - k * 0.45)
        tx, ty = px + math.sin(th2) * VV_LEN, py + math.cos(th2) * VV_LEN
        tm = c.disc(tx, ty, 2.6 - k * 0.6)
        col = KG['fire3'] if bob == 'fire' else KG['water2']
        c.put(tm, col, 0.5 - k * 0.12)
        g.add(tm, LG['fire'] if bob == 'fire' else LG['aqua'], 0.4 - k * 0.1)
    elem_orb(c, g, bx, by, bob, 3.2, t, gain=1.2)
    if f in (0, 12):                                                # it turns into the other element at each end
        star4(c, g, bx, by, 5, core=K['white'], col=K['cyan3'], edge=K['cyan2'], light=L['cyan'], gain=1.3)
    if 2 <= abs(vel) * 10:
        speed_lines(c, g, bx, by, 1 if vel > 0 else -1, 0, 1, 4205 + f, count=3, spread=3, length=(3, 6))
    for i, h in enumerate(VV_HITS):                                 # Reacción: roba 1
        rising_card(c, g, f, h + 2, 14 if i == 0 else 74, 54, 34, life=7, seed=5 + i)
    motes(c, g, t, 4207, 6, (4, 8, 84, 48), KG['pink3'], K['cyan3'], LG['pink'], gain=0.35)
    vignette(c, 0.72)
    if hit == 1:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Toxina Madura
TM_SIGIL = (58.0, 38.0)
TM_DROP = 6                # the drop leaves the flask
TM_LAND = 10


def toxina_madura_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    swamp(c, g, t)
    sx, sy = TM_SIGIL
    age = f - TM_LAND
    foe_sigil(c, g, sx, sy, t, hit=age if 0 <= age <= 8 else -99, r=8.0)
    n = 6 if TM_LAND <= f < 20 else 3
    split = (age, 3) if 0 <= age <= 3 else None
    fade = 1.0 if f < 20 else 1.0
    if f >= 20:                                                     # the extra ones burst one by one (the loop goes back to 3)
        n = 6 - min(3, f - 19)
    poison_glow(c, g, sx, sy, 9.0, 0.7 + (0.3 if n > 3 else 0.0))
    bubbles(c, g, sx, sy, t, n, 4301, radius=13.0, a=fade, split=split, big=1.3)
    if f >= 20:
        k = f - 19
        ang = -math.pi / 2 + (6 - k + 0.5) / 6 * 2 * math.pi + 0.3
        star4(c, g, sx + math.cos(ang) * 13, sy + math.sin(ang) * 10.4, 3, core=K['white'], col=KG['pois4'], edge=KG['pois3'],
              light=L2['poison'], gain=0.8)
    if f <= 2:
        ang = 0.0
    elif f <= 6:
        ang = 1.25 * ease_out((f - 2) / 4.0)
    elif f <= 13:
        ang = 1.25 * (1 - ease_in_out((f - 6) / 7.0))
    else:
        ang = 0.0
    fx, fy = 34.0, 17.0 + math.sin(t * 2 * math.pi) * 0.6
    lip_x, lip_y = ripe_flask(c, g, fx, fy, ang, t=t)
    if TM_DROP <= f < TM_LAND:                                      # the ripe drop falls in an arc
        u = (f - TM_DROP + 1) / (TM_LAND - TM_DROP)
        dx, dy = lerp(lip_x + 1, sx, u), lerp(lip_y, sy - 5, u * u) - math.sin(u * math.pi) * 3
        m = c.disc(dx, dy, 2.6) | c.disc(dx, dy - 2.2, 1.3)
        c.put(outline_mask(m), KG['pois0'])
        c.put(m, KG['pois2'])
        c.put(m & (c.x < dx), KG['pois3'])
        c.put(c.pixel(dx - 0.7, dy - 0.7), KG['pois4'])
        g.add(m, L2['poison'], 0.8)
    if 0 <= age <= 3:
        star4(c, g, sx, sy - 4, {0: 8, 1: 6, 2: 4, 3: 2}[age], core=K['white'], col=KG['pois4'], edge=KG['pois3'],
              light=L2['poison'], gain=1.4)
    sparks(c, g, f, TM_LAND, sx, sy - 4, 4303, 12, (0.8, 2.2), 6, POISON_SPARKS, L2['poison'], gravity=0.12)
    motes(c, g, t, 4305, 7, (4, 8, 84, 48), KG['pois3'], K['violet3'], L2['poison'], gain=0.35)
    vignette(c, 0.72)
    if age == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Contagio
CG_A = (24.0, 36.0)
CG_B = (64.0, 36.0)
CG_LAND = 5                 # the drop poisons the first sigil
CG_JUMP = (9, 15)           # the tendril leaves A and reaches B


def cg_arc(u):
    """The tendril's path from A up and over to B."""
    (ax, ay), (bx, by) = CG_A, CG_B
    cx, cy = (ax + bx) / 2, min(ay, by) - 22
    return ((1 - u) ** 2 * ax + 2 * (1 - u) * u * cx + u * u * bx, (1 - u) ** 2 * ay + 2 * (1 - u) * u * cy + u * u * by)


def contagio_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    misty_clearing(c, g, t)
    (ax, ay), (bx, by) = CG_A, CG_B
    j0, j1 = CG_JUMP
    foe_sigil(c, g, ax, ay, t, hit=f - CG_LAND if 0 <= f - CG_LAND <= 8 else -99, r=7.0)
    foe_sigil(c, g, bx, by, t + 0.31, hit=f - j1 if 0 <= f - j1 <= 8 else -99, r=7.0)
    out = 1.0 if f < 21 else 1 - (f - 20) / 4.0                    # both clear before the loop starts again
    if f >= CG_LAND:
        poison_glow(c, g, ax, ay, 7.0, 0.8 * out)
        bubbles(c, g, ax, ay, t, 3, 4401, radius=9.0, a=out)
    if f >= j1:
        poison_glow(c, g, bx, by, 7.0, 0.8 * out)
        bubbles(c, g, bx, by, t + 0.4, 3, 4402, radius=9.0, a=out, split=None)
    if f < CG_LAND:                                                 # the drop on A
        u = (f + 1) / CG_LAND
        dx, dy = ax - 2, lerp(4, ay - 6, u * u)
        m = c.disc(dx, dy, 1.8) | c.disc(dx, dy - 1.5, 0.9)
        c.put(outline_mask(m), KG['pois0'])
        c.put(m, KG['pois2']); c.put(m & (c.x < dx), KG['pois3'])
        g.add(m, L2['poison'], 0.8)
    if f - CG_LAND in (0, 1, 2):
        star4(c, g, ax, ay - 5, {0: 7, 1: 5, 2: 3}[f - CG_LAND], core=K['white'], col=KG['pois4'], edge=KG['pois3'], light=L2['poison'])
    sparks(c, g, f, CG_LAND, ax, ay - 5, 4403, 9, (0.7, 1.8), 5, POISON_SPARKS, L2['poison'], gravity=0.12)
    if j0 - 1 <= f <= j1 + 2:                                       # the tendril: a head that runs along the arc, a tail behind
        head = min(1.0, max(0.0, (f - j0 + 1) / (j1 - j0 + 1)))
        tail = max(0.0, head - 0.55) if f <= j1 else min(1.0, (f - j1) / 2.0 * 0.5 + 0.45)
        k = 1.0 if f <= j1 else 1 - (f - j1) / 3.0
        n = 28
        for i in range(n + 1):
            u = tail + (head - tail) * i / n
            x, y = cg_arc(u)
            y += math.sin(u * 14 + t * 2 * math.pi * 3) * 1.2
            w = 0.5 + 0.9 * (i / n)
            m = c.disc(x, y, w)
            c.put(m, KG['pois2'] if i < n * 0.7 else KG['pois3'], k)
            g.add(m, L2['poison'], 0.6 * k)
        if f <= j1:
            hx, hy = cg_arc(head)
            star4(c, g, hx, hy, 3, core=K['white'], col=KG['pois4'], edge=KG['pois3'], light=L2['poison'], gain=1.2)
    if f - j1 in (0, 1, 2):
        star4(c, g, bx, by - 5, {0: 8, 1: 6, 2: 3}[f - j1], core=K['white'], col=KG['pois4'], edge=KG['pois3'], light=L2['poison'], gain=1.3)
    sparks(c, g, f, j1, bx, by - 5, 4405, 12, (0.8, 2.2), 6, POISON_SPARKS, L2['poison'], gravity=0.12)
    motes(c, g, t, 4407, 7, (4, 8, 84, 48), KG['pois3'], K['teal3'], L2['poison'], gain=0.35)
    vignette(c, 0.72)
    if f == j1:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Desenvainar
DS_DECK = (15.0, 46.0)
DS_SIGIL = (70.0, 24.0)
DS_FLIPS = (1, 4, 7, 10, 13)     # cards flipping up; the last one is a plain card and ends the chain
DS_FLY = 3                       # frames a dagger flies


def desenvainar_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    card_table(c, g, t)
    sx, sy = DS_SIGIL
    hits = [b + 3 + DS_FLY for b in DS_FLIPS[:-1]]
    hit = since(f, hits)
    foe_sigil(c, g, sx, sy, t, hit=hit, r=6.5)
    dx0, dy0 = DS_DECK
    for i in range(4):                                              # the deck
        paint_card(c, g, dx0 - i * 1.0, dy0 - i * 1.5, 1.0, size=1.2)
    for i, b in enumerate(DS_FLIPS):
        a = f - b
        last = i == len(DS_FLIPS) - 1
        cx, cy = dx0 + 8 + i * 5, dy0 - 14
        if 0 <= a <= 2:                                             # flipping up off the deck
            k = ease_out((a + 1) / 3.0)
            x, y = lerp(dx0, cx, k), lerp(dy0 - 3, cy, k)
            paint_card(c, g, x, y, math.cos(a * 1.2), face=last and a == 2, size=1.2, glow=0.4)
        elif not last and a == 3:                                   # a hidden dagger: the card turns into it
            star4(c, g, cx, cy, 5, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
            ang = math.atan2(sy - cy, sx - cx)
            dagger(c, g, cx - math.cos(ang) * 6, cy - math.sin(ang) * 6, ang, 0.36, t)
        elif not last and 4 <= a < 4 + DS_FLY:                      # it flies at the sigil
            u = ease_in_out((a - 3) / DS_FLY)
            ang = math.atan2(sy - cy, sx - cx)
            ux, uy = dir_of(ang)
            tx, ty = lerp(cx, sx - ux * 4, u), lerp(cy, sy - uy * 4, u)
            gx, gy = tx - ux * 14.4, ty - uy * 14.4
            speed_lines(c, g, gx, gy, ux, uy, 1, 4501 + f + i, count=4, spread=4, length=(4, 8))
            dagger(c, g, gx, gy, ang, 0.36, t)
        elif last and 3 <= a <= 8:                                  # a plain card: the chain ends, it goes to the hand
            k = ease_out(min(1.0, (a - 2) / 4.0))
            fade = 1.0 if a <= 6 else 1 - (a - 6) / 3.0
            paint_card(c, g, cx, lerp(cy, 14, k), 1.0, face=True, size=1.2, alpha=fade)
            if a == 6:
                star4(c, g, cx, lerp(cy, 14, k) - 8, 3, col=K['violet3'], edge=K['violet2'], light=L['violet'])
    if 0 <= hit <= 2:
        star4(c, g, sx - 4, sy, {0: 7, 1: 5, 2: 3}[hit], core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
    for h in hits:
        sparks(c, g, f, h, sx - 4, sy, 4503 + h, 8, (0.8, 2.0), 5, VIOLET_SPARKS, L['violet'], gravity=0.12)
    motes(c, g, t, 4505, 6, (4, 8, 84, 48), K['violet3'], K['cyan3'], L['violet'], gain=0.35)
    vignette(c, 0.72)
    if hit == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Soborno
SB_PURSE = (16.0, 14.0)
SB_SIGIL = (60.0, 30.0)
SB_OUT = 4               # the big coin leaves the purse
SB_HIT = 10
SB_BACK = (12, 14)       # the two small coins leave the sigil (each takes 5 frames back)


def big_coin(c, g, x, y, phase, r=4.6, a=1.0, flash=0.0):
    """A heavy gold coin spinning edge-on and back, stamped with a crown."""
    w = max(0.7, r * abs(math.cos(phase)))
    dx, dy = (c.x - x) / w, (c.y - y) / r
    m = dx * dx + dy * dy <= 1
    if not m.any():
        m = c.pixel(x, y)
    rim = m & ~(((c.x - x) / max(0.5, w - 1.2)) ** 2 + ((c.y - y) / (r - 1.2)) ** 2 <= 1)
    c.put(outline_mask(m), K['ink'], a)
    c.put(m, KG['gold2'], a)
    c.put(m & (dx + dy < -0.2), KG['gold3'], a)
    c.put(rim & (dx + dy > 0.3), KG['gold1'], a)
    c.put(rim & (dx + dy < -0.6), K['white'], 0.6 * a)
    if w > 2.5:                                                     # the stamped crown
        crown = (np.abs(c.y - y - 0.5) <= 1.0) & (np.abs(c.x - x) <= w * 0.45)
        crown |= (c.y >= y - 2) & (c.y < y - 0.5) & ((np.floor((c.x - x) / max(0.6, w * 0.3)) % 2) == 0) & (np.abs(c.x - x) <= w * 0.45)
        c.put(crown & m, KG['gold1'], a)
    g.add(m, LG['gold'], 0.35 * a)
    if flash > 0:
        c.put(m, K['white'], flash * a)
        g.add(m, L['warm'], 0.8 * flash)
    return m


def small_coin(c, g, x, y, phase, a=1.0):
    w = 1.0 + 1.8 * abs(math.cos(phase))
    m = (((c.x - x) / w) ** 2 + ((c.y - y) / 2.8) ** 2) <= 1
    if not m.any():
        m = c.pixel(x, y)
    c.put(outline_mask(m), K['ink'], a)
    c.put(m, KG['gold2'], a)
    c.put(m & (c.x < x) & (c.y < y), KG['gold3'], a)
    g.add(m, LG['gold'], 0.4 * a)


def soborno_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    tavern(c, g, t)
    sx, sy = SB_SIGIL
    age = f - SB_HIT
    foe_sigil(c, g, sx, sy, t, hit=age if 0 <= age <= 8 else -99, r=6.5)
    px, py = SB_PURSE
    swell = 0.0
    for i, b in enumerate(SB_BACK):
        if 0 <= f - (b + 5) <= 2:
            swell = 0.12 * (1 - (f - b - 5) / 3)
    jolt = 1 if f in (SB_OUT - 1, SB_OUT) else 0
    sway = math.sin(t * 2 * math.pi) * 0.6
    c.put(c.line(px, 0, px + sway, py), KG['wood1'])                 # its cord from the beam
    purse(c, g, px + sway, py - jolt, sx=1.0 + swell, sy=1.0 + swell, size=1.5, open_=SB_OUT - 1 <= f <= SB_OUT + 1 or any(0 <= f - (b + 4) <= 1 for b in SB_BACK))
    if SB_OUT <= f < SB_HIT:                                        # the heavy coin: up out of the purse and into the sigil
        u = (f - SB_OUT + 1) / (SB_HIT - SB_OUT)
        x = lerp(px + 2, sx - 5, ease_in_out(u))
        y = lerp(py + 4, sy, u) - math.sin(u * math.pi) * 14
        if u > 0.4:
            speed_lines(c, g, x, y, 1, 0.3, 1, 4601 + f, count=4, spread=3, length=(4, 8))
        big_coin(c, g, x, y, -0.6 + u * 1.2, r=5.5)
    if 0 <= age <= 3:
        star4(c, g, sx - 4, sy, {0: 10, 1: 7, 2: 4, 3: 2}[age], core=K['white'], col=KG['gold3'], edge=KG['gold2'], light=LG['gold'], gain=1.4)
    sparks(c, g, f, SB_HIT, sx - 4, sy, 4603, 12, (1.0, 2.4), 6, GOLD_SPARKS, LG['gold'], gravity=0.15)
    for i, b in enumerate(SB_BACK):                                 # +2 de oro: two small coins hop back into the purse
        a = f - b
        if 0 <= a <= 4:
            u = (a + 1) / 5.0
            x = lerp(sx - 6, px + 1, u)
            y = lerp(sy - 2, py + 9, u) - math.sin(u * math.pi) * (16 + i * 4)
            small_coin(c, g, x, y, a * 1.3 + i)
        if a == 5:
            star4(c, g, px + 1, py + 2, 3, core=K['white'], col=KG['gold3'], edge=KG['gold2'], light=LG['gold'])
    motes(c, g, t, 4605, 6, (4, 8, 84, 48), KG['gold3'], K['violet3'], LG['gold'], gain=0.35)
    vignette(c, 0.72)
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Baño de Oro
BO_CARD = (48.0, 38.0)
BO_POUR = (5, 12)        # the stream runs; the gold covers the card top to bottom
BO_RISE = (16, 21)       # the golden card rises to the hand
BO_NEW = 19              # a plain card fades in where it stood


def crucible(c, g, x, y, tilt):
    """A clay crucible on tongs, glowing molten gold inside, tipped by `tilt` (radians, + = pouring to the right)."""
    ux, uy = math.cos(tilt), math.sin(tilt)
    dx, dy = c.x - x, c.y - y
    lx, ly = dx * ux + dy * uy, -dx * uy + dy * ux
    body = (np.abs(lx) <= 5.0 - np.clip(ly, 0, 6) * 0.25) & (ly >= -2.5) & (ly <= 5.5)
    lip = (np.abs(lx) <= 5.8) & (ly >= -3.5) & (ly < -2.0)
    m = body | lip
    c.put(outline_mask(m), K['ink'])
    c.put(m, KG['clay1'])
    c.put(m & (lx < -1.5), KG['clay2'])
    c.put(m & (lx > 3.0), KG['clay0'])
    melt = (np.abs(lx) <= 4.6) & (ly >= -2.6) & (ly < -1.6)
    c.put(melt, KG['gold3'])
    c.put(melt & (lx > 1), KG['gold2'])
    g.add(melt, LG['gold'], 0.9)
    g.add(c.disc(x + uy * 3, y - ux * 3, 4.0), LG['ember'], 0.25)
    tong = c.line(x - ux * 5 - 10, y - uy * 5 - 6, x - ux * 5, y - uy * 5) | c.line(x - ux * 5 - 10, y - uy * 5 - 4, x - ux * 5, y - uy * 5 + 1)
    c.put(tong, KG['iron1'])
    return x + ux * 5.6 - uy * 3.0, y + uy * 5.6 + ux * -3.0      # the lip it pours from


def gilt_card(c, g, x, y, level, size=2.0, alpha=1.0, glint=None):
    """The card, gold from its top edge down to `level` (0..1 of its height)."""
    m = paint_card(c, g, x, y, 1.0, alpha=alpha, glow=0.2, size=size)
    if level <= 0:
        return m
    h = 6.5 * size
    top = y - h
    gold = m & (c.y <= top + 2 * h * level)
    inner = erode(m)
    c.put(gold, KG['gold1'], alpha)
    c.put(gold & inner, KG['gold2'], alpha)
    c.put(gold & erode(inner) & (c.x - x + (c.y - y) * 0.5 < -4), KG['gold3'], alpha)
    c.put(gold & inner & ~erode(inner) & (c.x > x + 2), KG['gold1'], alpha)
    rune = gold & inner & ((np.abs(c.x - x) / (4.5 * size * 0.5) + np.abs(c.y - y) / (3.0 * size)) <= 1.0)
    c.put(rune, KG['gold3'], alpha)
    c.put(rune & (np.abs(c.x - x) < 0.6) & (np.abs(c.y - y) < 1.6), K['white'], alpha)
    g.add(rune, LG['gold'], 0.5 * alpha)
    g.add(outline_mask(m), LG['gold'], 0.2 * alpha)
    edge = m & (np.abs(c.y - (top + 2 * h * level)) < 0.8) & (level < 1)
    c.put(edge, KG['gold3'], alpha)                                 # the molten front running down
    g.add(edge, LG['ember'], 0.7 * alpha)
    if glint is not None:
        band = gold & inner & (np.abs((c.x - x) - (c.y - y) * 0.6 - glint) < 1.3)
        c.put(band, K['white'], alpha)
        g.add(band, L['white'], 0.7 * alpha)
    return m


def bano_de_oro_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    forge_night(c, g, t)
    x, y = BO_CARD
    p0, p1 = BO_POUR
    r0, r1 = BO_RISE
    if f < 3:
        tilt = 0.0
    elif f < p0:
        tilt = 0.9 * ease_out((f - 2) / (p0 - 2))
    elif f <= p1:
        tilt = 0.9
    elif f <= p1 + 4:
        tilt = 0.9 * (1 - ease_in_out((f - p1) / 4.0))
    else:
        tilt = 0.0
    lx, ly = crucible(c, g, 30.0, 12.0 + math.sin(t * 2 * math.pi) * 0.5, tilt)
    level = 0.0 if f < p0 + 1 else min(1.0, (f - p0) / (p1 - p0))
    if f >= r0:
        level = 1.0
    if p0 <= f <= p1:                                               # the stream of molten gold
        top_y = y - 13
        for yy in range(int(ly), int(top_y) + 1):
            k = (yy - ly) / max(1.0, top_y - ly)
            sxx = lerp(lx, x, k * k) + math.sin(yy * 0.7 + f) * 0.5
            m = c.pixel(sxx, yy) | c.pixel(sxx + 1, yy)
            c.put(m, KG['gold3'] if (yy + f) % 3 else K['white'])
            g.add(m, LG['gold'], 0.9)
        sparks(c, g, f, f, x, y - 13, 4701 + f, 3, (0.5, 1.4), 3, GOLD_SPARKS, LG['gold'], gravity=0.2, spread=(0.3, math.pi - 0.3))
    if f < r0:
        glint = -10 + (f - 13) * 6 if 13 <= f <= 15 else None
        gilt_card(c, g, x, y + math.sin(t * 2 * math.pi) * 0.5, level, glint=glint)
        if f == 13:
            star4(c, g, x + 7, y - 11, 6, core=K['white'], col=KG['gold3'], edge=KG['gold2'], light=LG['gold'], gain=1.5)
    elif f <= r1 + 1:                                               # the golden card rises to the hand
        k = ease_in_out(min(1.0, (f - r0 + 1) / (r1 - r0 + 1)))
        fade = 1.0 if f <= r1 else 0.4
        gilt_card(c, g, x, lerp(y, 6, k), 1.0, alpha=fade)
        sparks(c, g, f, r0, x, y, 4703, 10, (0.6, 1.6), 6, GOLD_SPARKS, LG['gold'], gravity=-0.05)
    if f >= BO_NEW:                                                 # a plain card fades in where it stood
        paint_card(c, g, x, y, 1.0, alpha=min(1.0, (f - BO_NEW + 1) / 4.0), size=2.0, glow=0.2)
    if f >= BO_NEW or f < r0:
        pass
    motes(c, g, t, 4705, 7, (4, 8, 84, 48), KG['gold3'], KG['spoil3'], LG['gold'], gain=0.4)
    vignette(c, 0.72)
    return c, g


ILLUSTRATIONS = {
    'herida_que_no_cierra': herida_que_no_cierra_frame,
    'vaiven': vaiven_frame,
    'toxina_madura': toxina_madura_frame,
    'contagio': contagio_frame,
    'desenvainar': desenvainar_frame,
    'soborno': soborno_frame,
    'bano_de_oro': bano_de_oro_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
