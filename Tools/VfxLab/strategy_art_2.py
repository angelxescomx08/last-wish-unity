"""Animated pixel-art illustrations for the strategy cards (Domain StrategyContent; 88x64, 24 frames at 12 fps, seamless loop), second
part: the mage's Invierno, Magia Salvaje and Números Rojos. Props shared with strategy_art.py; docs/art-style.md for the vocabulary (frozen = a
block of ice round the sigil; mana she owes = crimson crystals).
  picahielo         Picahielo (Congelado: 7 más y roba 1): the pick bites a frozen sigil twice and a card springs out of the crack.
  estalactita       Estalactita (Aire; con reacción, 9 más): an icicle rides the wind down on a wet sigil and it freezes with a burst.
  hacer_anicos      Hacer Añicos (pierde el 40 % de su vida): the frozen block breaks into panes and the bar of life with it.
  ventisca_eterna   Ventisca Eterna (si congelas a uno, Agua a los demás): one sigil freezes and drops fly off it to the others, round and round.
  era_glacial       Era Glacial (no despiertan hasta que los golpees): suns and moons go by over the mammoth ice and nothing melts.
  hechizo_roto      Hechizo Roto (2 efectos al azar cada vez): a cracked card whose two halves never settle on the same signs.
  polimorfia        Polimorfia (pasa a ser otro enemigo): a sigil goes up in pink smoke and what comes out is a toad, a bat, a mushroom.
  numeros_locos     Números Locos (de la mitad al triple): the numbers of three cards spin like reels and stop anywhere.
  magia_salvaje     Magia Salvaje (se convierte en otra carta): what goes into the whirl comes out as something else.
  fiado             Fiado (+2 de maná; debes 2): a hand of shadow lends two crystals and writes two red ones on the slate.
  intereses         Intereses (4 más por maná que debas): each red crystal that lights up makes the bolt bigger.
  numeros_rojos     Números Rojos (gasta maná que no tienes): the needle passes the zero and the row goes on in red.
  embargo           Embargo (8 a todos por cada maná; ya no debes): the seal comes down on the bill and the red crystals fly at everyone.
  bancarrota        Bancarrota (debe el maná que quieras; más de 9, mueres): crystals pour out and nine red lamps climb round a skull.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, ellipse_ring, flame
from warrior_art import shake
from rogue_pool_art import mana_drop, purse
from rogue_pool_art_2 import paint_card, card_mask
from rogue_pool_art_4 import nebula, gambling_den, die_in_air
from rogue_pool_art_5 import type_card
from rogue_pool_art_6 import vault, skull, hp_bar
from warrior_pool_art import foe_sigil, KW, LW
from warrior_pool_art_4 import snowfall, snowy_pass, frozen_lake
from mage_pool_art import KG, LG, lerp, smoke, elem_glyph, arcane_hall, drip_cave, reaction_burst, mana_row, ELEM
from mage_pool_art_2 import tornado
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from combo_art_2 import KINDS, PINK, FIRE
from strategy_art import sheet, writing, SHEET, SILVER, LSILVER, INKS

ICE = (hexc('#ffffff'), hexc('#bfeaff'), hexc('#6fb8ea'), hexc('#2f6cae'), hexc('#1a3c70'))
LICE = np.array([0.35, 0.75, 1.0, 1])
DEBT = (KW['crim5'], KW['crim4'], KW['crim2'])

DIGITS = {'0': '75557', '1': '26227', '2': '71747', '3': '71717', '4': '55711', '5': '74717', '6': '74757', '7': '71122', '8': '75757', '9': '75717', '-': '00700', 'x': '05250', '+': '02720', '/': '11244', '%': '51245'}


def digits(c, text, x, y, s=2):
    """The mask of a number in a 3x5 pixel font, centred at (x, y); s = pixels per dot."""
    w = (len(text) * 4 - 1) * s; m = np.zeros((AH, AW), bool); x0, y0 = int(round(x - w / 2.0)), int(round(y - 2.5 * s))
    for i, ch in enumerate(text):
        for r, row in enumerate(DIGITS[ch]):
            for b in range(3):
                if int(row) >> (2 - b) & 1:
                    a0, b0 = x0 + (i * 4 + b) * s, y0 + r * s; m[max(0, b0):max(0, b0 + s), max(0, a0):max(0, a0 + s)] = True
    return m


def ice_block(c, g, x, y, r, f=0, a=1.0, flash=0.0, cracks=0, seed=3):
    """A rough block of ice of radius r that you can see through; cracks 0..3 open across it."""
    rng = np.random.default_rng(seed); n = 9; pts = []
    for i in range(n):
        an = i * 2 * math.pi / n + 0.2; rr = r * (0.94 + 0.16 * rng.random()); pts.append((x + math.cos(an) * rr, y + math.sin(an) * rr * 1.04))
    m = c.poly(pts); c.put(outline_mask(m), K['ink'], a); rim = m & ~erode(erode(m)); c.put(m, ICE[2], 0.42 * a); c.put(m & (c.x + c.y < x + y - r * 0.55), ICE[1], 0.55 * a); c.put(m & (c.x + c.y > x + y + r * 0.75), ICE[3], 0.45 * a); c.put(rim, ICE[1], a); c.put(m & ~erode(m) & (c.x + c.y < x + y), ICE[0], a); c.put(m & ~erode(m) & (c.x + c.y >= x + y), ICE[2], a)
    for k in (-0.35, 0.2):                                             # reflections that slide along the face
        l = m & (np.abs((c.x - x) + (c.y - y) * 0.6 - k * r * 2) < 0.7) & (np.abs(c.y - y) < r * 0.6); c.put(l, ICE[0], 0.7 * a)
    for i in range(cracks):
        an = -0.9 + i * 2.2; px, py = x + math.cos(an) * r * 0.9, y + math.sin(an) * r * 0.9
        for j in range(3):
            qx, qy = lerp(px, x, 0.42) + rng.uniform(-2.5, 2.5), lerp(py, y, 0.42) + rng.uniform(-2.5, 2.5); l = c.line(px, py, qx, qy); c.put(l, ICE[0], a); c.put(shift(l, 1, 0) & m & ~l, ICE[4], 0.8 * a); g.add(l, LICE, 0.8 * a); px, py = qx, qy
    g.add(rim, LICE, 0.35 * a + flash); g.add(m, LICE, 0.08 * a + 0.7 * flash); (c.put(m, ICE[0], min(1.0, flash)) if flash > 0.05 else None); return m


def red_drop(c, g, x, y, size=1.5, lit=1.0, a=1.0):
    """A crystal of mana she owes: the same cut as mana, in crimson; an outline when it isn't due yet."""
    d = np.abs(c.x - x) / (2.6 * size) + np.abs(c.y - y) / (4.2 * size); m = d <= 1
    if lit <= 0.05:
        o = (d <= 1) & ~erode(m); c.put(o, KW['crim1'], a); return
    c.put(outline_mask(m), K['ink'], a); c.put(m, KW['crim2'], a); dx, dy = c.x - x, c.y - y; c.put(m & (dx + dy * 0.6 < 0.4), KW['crim4'], a); c.put(m & (dx + dy * 0.6 < -1.6 * size * 0.9), KW['crim5'], a); g.add(m, LW['crimson'], 0.7 * lit * a)


def shatter_panes(c, g, f, born, x, y, seed, n=14, life=7, speed=3.2, size=3.4, cols=ICE, light=LICE):
    a = f - born
    if not 0 <= a <= life:
        return
    rng = np.random.default_rng(seed)
    for i in range(n):
        an = rng.uniform(0, 2 * math.pi); sp = speed * rng.uniform(0.45, 1.1); px = x + math.cos(an) * sp * (a + 0.8); py = y + math.sin(an) * sp * (a + 0.8) * 0.8 + 0.16 * a * a; s = size * rng.uniform(0.5, 1.1) * (1 - a / (life + 3.0)); r = rng.uniform(0, 6.3) + a * 0.7
        p = c.poly([(px + math.cos(r + k) * s * q, py + math.sin(r + k) * s * q) for k, q in ((0, 1.3), (2.2, 0.8), (4.0, 1.0))]); c.put(outline_mask(p), K['ink']); c.put(p, cols[1]); c.put(p & (c.x < px), cols[0]); g.add(p, light, 0.7)


# ---------------------------------------------------------------------------------------- Invierno
def picahielo_frame(f):
    t = f / FRAMES; c, g = blank(); frozen_lake(c, g, t); hits = (7, 14); x, y = 40.0, 38.0; age = last_hit(f, hits); broke = 14 <= f < 21; j = (1 if f % 2 else -1) if 0 <= age <= 1 else 0
    foe_sigil(c, g, x + j, y, t, r=9.0, hit=age); ice_block(c, g, x + j, y, 15.5, f, a=1.0 if f < 21 else 1.0, flash=max(0.0, 0.7 - age * 0.35) if age >= 0 else 0.0, cracks=0 if f < 7 or f >= 22 else 1 if f < 14 else 3)
    ph = 0.0                                                           # the pick: raised, down, raised, down
    for h in hits:
        if h - 4 <= f <= h:
            ph = max(ph, ((f - h + 4) / 4.0) ** 2.2)
        elif h < f <= h + 4:
            ph = max(ph, 1 - ease_in_out((f - h) / 4.0))
    ang = lerp(-1.0, -2.55, ph); px, py = 76.0, 46.0; ux, uy = math.cos(ang), math.sin(ang); dx, dy = c.x - px, c.y - py; u, v = dx * ux + dy * uy, -dx * uy + dy * ux
    haft = (u >= -6) & (u <= 29) & (np.abs(v) <= 1.5); head = (np.abs(u - 29 + 0.018 * v * v) <= 2.0 * np.clip(1 - np.abs(v) / 14.5, 0.12, 1)) & (np.abs(v) <= 14); c.put(outline_mask(haft | head), K['ink']); c.put(haft, hexc('#7a4a30')); c.put(haft & (v < 0), hexc('#a8683e')); c.put(haft & (np.floor(u) % 5 == 0) & (u < 8), GOLD[1]); c.put(head, SILVER[1]); c.put(head & (u > 29), SILVER[0]); c.put(head & (np.abs(v) > 11), CYA[0]); g.add(head & (np.abs(v) > 10), L['cyan'], 0.6)
    hx, hy = 50.0, 29.0
    for i, h in enumerate(hits):
        burst(c, g, f, h, hx, hy, ICE, LICE, 7201 + i, arm=13 + 5 * i, count=14 + 6 * i, reach=15); shatter_panes(c, g, f, h, hx, hy, 7203 + i, n=6 + 5 * i, size=2.4)
    a = f - 15
    if 0 <= a <= 7:                                                    # what was inside
        u2 = ease_out(min(1.0, a / 4.0)); type_card(c, g, lerp(x, 17, u2), lerp(y - 6, 17, u2), 'attack', wscale=max(0.25, abs(math.cos(a * 0.9))) if a < 5 else 1.0, size=0.8 + 0.6 * u2, glow=0.7, alpha=1.0 if a < 6 else 0.6)
    if f in hits:
        shake(c, g, -1, 1)
    snowfall(c, g, t, 18, seed=7205); finish(c, g, t, 7206, ICE[1], VIO[0], LICE); return c, g


def icicle(c, g, x, tip, h, w, a=1.0):
    """An icicle: its point at (x, tip), h tall, w half wide at the top."""
    u = np.clip((tip - c.y) / h, 0, 1); m = (c.y <= tip) & (c.y >= tip - h) & (np.abs(c.x - x) <= w * u ** 0.8 + 0.3 + 0.5 * np.sin(c.y * 0.9) * u); c.put(outline_mask(m), K['ink'], a); c.put(m, ICE[2], a); c.put(m & (c.x < x), ICE[1], a); c.put(m & (np.abs(c.x - x + w * u * 0.45) < 0.6), ICE[0], a); c.put(m & (c.x > x + w * u * 0.5), ICE[3], a); g.add(m, LICE, 0.3 * a)


def estalactita_frame(f):
    t = f / FRAMES; c, g = blank(); drip_cave(c, g, t); x, y = 46.0, 49.0; hit = 12; roof = 9
    for i, (ix, h) in enumerate(((12, 13), (22, 9), (68, 11), (78, 15))):
        icicle(c, g, ix, roof + h, h + 6, 3.0)
    foe_sigil(c, g, x, y, t, r=8.0, hit=f - hit if f >= hit else -99)
    if f < hit:                                                        # it is wet, and the wind comes for the ice
        for i in range(3):
            q = (f * 2 + i * 5) % 14; m = c.disc(x - 8 + i * 8, y - 7 + q * 0.9, 1.3); c.put(m, BLUE[1]); g.add(m, LB, 0.7)
    grow = min(1.0, (f + 5) / 9.0) if f < 9 else 1.0
    if f < 9:
        sh = (1 if f % 2 else -1) if f >= 6 else 0; icicle(c, g, x + sh, roof + 26 * grow, 26 * grow + 6, 6.0 * (0.4 + 0.6 * grow))
    elif f < hit:
        u = ((f - 8) / 4.0) ** 1.3; icicle(c, g, x, roof + 26 + u * 16, 30, 6.0)
        for i in range(4):
            l = c.line(x - 9 + i * 6, 2 + i * 3, x - 9 + i * 6, 16 + i * 3 + u * 8); c.put(l, ICE[1], 0.7); g.add(l, L['cyan'], 0.5)
    for i in range(2):                                                 # a coil of air round it
        for k in range(16):
            an = t * 4 * math.pi + i * math.pi + k * 0.13; yy = 14 + (k / 15.0) * 22; m = c.pixel(x + math.cos(an) * (9 + 0.3 * k), yy + math.sin(an) * 2.2); on = f < hit; c.put(m, CYA[0], (k / 16.0) if on else 0.0); g.add(m, L['cyan'], (k / 16.0) * 0.7 if on else 0.0)
    if f >= hit:
        a = f - hit; k = ease_out(min(1.0, a / 3.0)); keep = 1.0 if f < 21 else 1 - (f - 20) / 4.0; ice_block(c, g, x, y, 13.0 * k, a=keep, flash=max(0.0, 0.8 - a * 0.3), seed=7)
        for i in range(5):                                             # spikes that grow out of the floor
            px = x + (i - 2) * 9; h = (13 - abs(i - 2) * 3.4) * k * keep
            if h > 2:
                p = c.poly([(px - 2.6, 61), (px + 2.6, 61), (px + (i - 2) * 1.6, 61 - h)]); c.put(outline_mask(p), K['ink']); c.put(p, ICE[2]); c.put(p & (c.x < px), ICE[1]); g.add(p, LICE, 0.4)
        if a <= 7:
            reaction_burst(c, g, x, y - 2, a, 'water', 'air', size=1.7, gain=1.3)
    burst(c, g, f, hit, x, y - 8, PINK, LG['pink'], 7211, arm=20, count=18, reach=22); shatter_panes(c, g, f, hit, x, y - 10, 7212, n=9, size=3.0)
    if f == hit:
        shake(c, g, 0, 2)
    finish(c, g, t, 7213, ICE[1], PINK[1], LICE); return c, g


def hacer_anicos_frame(f):
    t = f / FRAMES; c, g = blank(); snowy_pass(c, g, t); x, y = 44.0, 30.0; hit = 9; back = max(0.0, (f - 19) / 5.0)
    if f < hit or f >= 20:
        a = 1.0 if f < hit else back; k = 1.0 if f < hit else 0.75 + 0.25 * back; foe_sigil(c, g, x, y, t, r=11.0 * k, a=0.9 * a) if a > 0.3 else None; ice_block(c, g, x, y, 20.0 * k, a=a, cracks=0 if f < 5 or f >= 20 else 1 if f < 7 else 3, flash=0.25 * (f - 5) if 5 <= f < hit else 0.0, seed=11)
    else:
        a = f - hit; shatter_panes(c, g, f, hit, x, y, 7221, n=30, life=10, speed=3.6, size=5.4); foe_sigil(c, g, x, y, t, r=11.0 * max(0.55, 1 - a * 0.06), hit=min(4, a))
        for i in range(3):
            r = 6 + a * (4.6 + i * 1.7); ring(c, g, x, y, r, ICE[1 if i else 0], LICE, max(0.0, 0.9 - a * 0.1), 1.0)
    burst(c, g, f, hit, x, y, ICE, LICE, 7222, arm=34, count=30, reach=36)
    full = 1.0 if f < hit else 0.6 if f < 20 else 0.6 + 0.4 * back; hp_bar(c, g, 44, 58, 50, full, flash=max(0.0, 1 - (f - hit) / 3.0) if f >= hit else 0.0)
    if hit <= f <= hit + 6:                                            # the piece that comes off the bar
        u = (f - hit) / 6.0; w = c.rect(49, int(56 + u * 7), 68, int(59 + u * 7)); c.put(w, ICE[1], 1 - u); g.add(w, LICE, 1 - u)
    if f in (hit, hit + 1):
        shake(c, g, 2 if f == hit else -1, -1)
    finish(c, g, t, 7223, ICE[1], KW['crim4'], LICE); return c, g


def ventisca_eterna_frame(f):
    t = f / FRAMES; c, g = blank(); snowy_pass(c, g, t); spots = ((44, 14), (71, 40), (17, 40)); turn = f // 8; q = f % 8
    for k in range(3):                                                 # the storm that never stops
        for j in range(24):
            a = t * 2 * math.pi + k * 2.09 + j * 0.10; m = c.pixel(44 + math.cos(a) * (36 - k * 3), 32 + math.sin(a) * (25 - k * 3)); c.put(dilate(m) if j > 17 else m, ICE[1] if j > 12 else ICE[2], j / 24.0); g.add(m, LICE, 0.5 * j / 24.0)
    for i, (sx, sy) in enumerate(spots):
        on = i == turn; hit = q - 5 if not on and q >= 5 else -99; foe_sigil(c, g, sx, sy, t, r=7.0, hit=hit)
        if on:
            k = ease_out(min(1.0, (q + 1) / 2.0)); ice_block(c, g, sx, sy, 11.5 * k, a=1.0 if q < 6 else 1 - (q - 5) / 3.0, flash=max(0.0, 0.7 - q * 0.35), seed=20 + i); burst(c, g, f, i * 8, sx, sy, ICE, LICE, 7231 + i, arm=13, count=12, reach=13)
        elif 1 <= q <= 5:                                              # its water, for the others
            x0, y0 = spots[turn]
            for d in range(2):
                u = min(1.0, max(0.0, (q - 0.5 - d * 0.8) / 4.0)); px, py = lerp(x0, sx, u), lerp(y0, sy, u) - math.sin(u * math.pi) * (5 - 14 * d); elem_glyph(c, g, px, py, 'water', s=1.2, gain=1.3, t=t) if 0 < u < 1 else None
        elif q >= 6:
            burst(c, g, f, turn * 8 + 6, sx, sy, BLUE, LB, 7235 + i, arm=8, count=10, reach=9)
    snowfall(c, g, t, 34, wind=1.6, seed=7238); finish(c, g, t, 7239, ICE[1], BLUE[0], LICE); return c, g


def era_glacial_frame(f):
    t = f / FRAMES; c, g = blank(); snowy_pass(c, g, t); th = t * 2 * math.pi                                                      # sun and moon go round, the ice stays
    for i, (cols, light) in enumerate(((GOLD, LG['gold']), ((K['white'], hexc('#cfc3ea'), hexc('#6d5f9a')), L['violet']))):
        a = th + i * math.pi - math.pi; px, py = 44 + math.cos(a) * 38, 36 + math.sin(a) * 30
        if py < 34:
            m = c.disc(px, py, 5.0); c.put(outline_mask(m), K['ink']); c.put(m, cols[1]); c.put(c.disc(px - 1, py - 1, 3.2), cols[0]); g.add(m, light, 0.7)
            if i:
                c.put(c.disc(px + 2, py - 1, 3.6), K['night0'] if 'night0' in K else K['ink'])
            else:
                for r in range(8):
                    b = r * math.pi / 4 + th; l = c.line(px + math.cos(b) * 7, py + math.sin(b) * 7, px + math.cos(b) * 9, py + math.sin(b) * 9); c.put(l, GOLD[0])
    for i, (sx, sy, r) in enumerate(((19, 46, 11.0), (69, 46, 11.0), (44, 38, 16.5))):
        h = c.poly([(sx - r * 1.1, 62), (sx - r * 0.95, sy - r * 0.6), (sx - r * 0.35, sy - r * 1.2), (sx + r * 0.45, sy - r * 1.12), (sx + r * 0.95, sy - r * 0.5), (sx + r * 1.12, 62)]); c.put(outline_mask(h), K['ink']); c.put(h, ICE[3]); foe_sigil(c, g, sx, sy, 0.0, r=r * 0.62, a=0.95)
        c.put(h, ICE[2], 0.38); c.put(h & (c.x - sx + (c.y - sy) * 0.5 < -r * 0.35), ICE[1], 0.6); c.put(h & ~erode(h), ICE[1]); c.put(h & ~erode(h) & (c.x < sx), ICE[0]); c.put(h & (c.x - sx + (c.y - sy) * 0.5 > r * 0.75), ICE[4], 0.5); g.add(h & ~erode(erode(h)), LICE, 0.35)
        sweep = -r * 1.4 + ((t * 2 + i * 0.33) % 1) * r * 3.4; l = h & (np.abs((c.x - sx) + (c.y - sy) * 0.5 - sweep) < 1.4); c.put(l, ICE[0], 0.85); g.add(l, LICE, 0.8)
        cap = h & (c.y < sy - r * 0.92 + 1.2 * np.sin(c.x * 0.9)); c.put(cap, K['white'])
        for d in range(2):                                             # drops that try and freeze again
            q = (f + i * 5 + d * 12) % 24
            if q < 7:
                m = c.disc(sx + (d - 0.4) * r, sy - r * 0.6 + q * 1.3, 1.1); c.put(m, BLUE[0] if q < 5 else ICE[0])
    snowfall(c, g, t, 26, seed=7241); finish(c, g, t, 7242, ICE[1], GOLD[0], LICE); return c, g


# ---------------------------------------------------------------------------------------- Magia Salvaje
def wild_sign(c, g, x, y, n, s=1.0, a=1.0):
    """One of the random effects of wild magic, as a sign: blade, shield, drop, flame, card, heart, skull, die."""
    n %= 7
    if n == 0:
        m = c.line(x - 4 * s, y + 4 * s, x + 4 * s, y - 4 * s); m |= shift(m, 1, 0); h = c.line(x - 4 * s, y, x, y + 4 * s); c.put(dilate(m | h) & ~(m | h), K['ink'], a); c.put(m, SILVER[1], a); c.put(h, GOLD[0], a); g.add(m, LSILVER, 0.6 * a)
    elif n == 1:
        m = (np.abs(c.x - x) <= 4 * s) & (c.y >= y - 4 * s) & (c.y <= y + 5 * s - np.abs(c.x - x) * 1.1); c.put(outline_mask(m), K['ink'], a); c.put(m, BLUE[1], a); c.put(m & (c.x < x), BLUE[0], a); g.add(m, LB, 0.6 * a)
    elif n == 2:
        elem_glyph(c, g, x, y, 'water', s=1.7 * s, a=a, t=0.0)
    elif n == 3:
        elem_glyph(c, g, x, y, 'fire', s=1.7 * s, a=a, t=0.0)
    elif n == 4:
        m = (np.hypot(c.x - x + 2 * s, c.y - y + 1.5 * s) <= 2.6 * s) | (np.hypot(c.x - x - 2 * s, c.y - y + 1.5 * s) <= 2.6 * s) | ((np.abs(c.x - x) <= 4.4 * s - (c.y - y)) & (c.y >= y - 0.5 * s) & (c.y <= y + 4.5 * s)); c.put(outline_mask(m), K['ink'], a); c.put(m, KW['crim3'], a); c.put(m & (c.x + c.y < x + y - 1), KW['crim5'], a); g.add(m, LW['crimson'], 0.6 * a)
    elif n == 5:
        mana_drop(c, g, x, y, 1.15 * s)
    else:
        m = c.rect(int(x - 3 * s), int(y - 3.4 * s), int(x + 3 * s), int(y + 3.4 * s)); c.put(outline_mask(m), K['ink'], a); c.put(m, K['white'], a)
        for dx, dy in ((-1.7, -1.7), (0, 0), (1.7, 1.7)):
            c.put(c.disc(x + dx * s, y + dy * s, 0.8), K['ink'], a)


def hechizo_roto_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); x, y = 44.0, 31.0; w, h = 17, 25; turn = f // 6; q = f % 6; gap = 2.0 + (1.6 if q < 2 else 0.0) + 0.5 * math.sin(t * 4 * math.pi); jag = 3.4 * (np.abs(((c.y * 0.125) % 2) - 1) - 0.5) * 2 + (c.y - y) * 0.16
    pairs = ((0, 3), (5, 1), (4, 6), (2, 0))
    for s in (-1, 1):                                                  # two halves that no longer fit
        ox, oy = x + s * gap, y + s * 1.2; m = (np.abs(c.x - ox) <= w) & (np.abs(c.y - oy) <= h) & ~((np.abs(c.x - ox) > w - 1.5) & (np.abs(c.y - oy) > h - 1.5)); m &= (s * (c.x - ox - jag) > 0.6); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); c.put(m & (c.y < oy - h + 1.5), GOLD[0]); inn = m & (np.abs(c.x - ox) <= w - 2.5) & (np.abs(c.y - oy) <= h - 2.5); c.put(inn, K['violet1']); c.put(inn & (((c.x + c.y * s + f) % 9) < 1), K['violet2']); edge = m & (s * (c.x - ox - jag) < 2.0); c.put(edge, PINK[0]); g.add(edge, LG['pink'], 0.9)
        yy = oy - 11 if s < 0 else oy + 11; xx = ox + s * (8.5 if s < 0 else 8.0)
        if q < 3:                                                      # nothing written yet: signs flicker
            wild_sign(c, g, xx, yy, turn * 3 + q * (2 if s > 0 else 3) + (1 if s > 0 else 0), 0.95, 0.75)
        else:
            wild_sign(c, g, xx, yy, pairs[turn][0 if s < 0 else 1], 1.15)
    crack = (np.abs(c.x - x - jag) < 0.9 + 0.9 * (q < 2)) & (np.abs(c.y - y) < h); c.put(crack, K['white'], 0.9 if q < 3 else 0.5); g.add(dilate(crack), LG['pink'], 0.9 if q < 3 else 0.35)
    for i in range(4):
        burst(c, g, f, i * 6 + 3, x - 11, y - 12, (K['white'], PINK[0], VIO[1]), LG['pink'], 7251 + i, arm=9, count=8, reach=10, gravity=0.0); burst(c, g, f, i * 6 + 3, x + 11, y + 12, (K['white'], PINK[0], VIO[1]), LG['pink'], 7255 + i, arm=9, count=8, reach=10, gravity=0.0)
    finish(c, g, t, 7259, PINK[1], CYA[0], LG['pink']); return c, g


def polimorfia_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); x, y = 44.0, 33.0; hits = (3, 11, 19); age = last_hit(f, hits); who = 0 if f < 3 else 1 if f < 11 else 2 if f < 19 else 0; pop = 0.45 + 0.13 * age if 0 <= age <= 4 else 1.0; hop = -abs(math.sin(t * 6 * math.pi)) * 2.2; yy = y + 5 + hop
    ellipse = ellipse_ring(c, x, 54, 23, 4.5, 0.6); c.put(ellipse, PINK[1]); g.add(ellipse, LG['pink'], 0.6)
    eyecol = KW['crim4']
    if who == 0:                                                       # a toad with a crown
        s = pop; b = (((c.x - x) / (14.5 * s)) ** 2 + ((c.y - yy - 4) / (10 * s)) ** 2) <= 1; hd = (((c.x - x) / (11.5 * s)) ** 2 + ((c.y - yy + 4 * s) / (7 * s)) ** 2) <= 1; ey = (np.hypot(c.x - x + 7 * s, c.y - yy + 10 * s) <= 3.6 * s) | (np.hypot(c.x - x - 7 * s, c.y - yy + 10 * s) <= 3.6 * s); m = b | hd | ey; c.put(outline_mask(m), K['ink']); c.put(m, hexc('#3c8a3a')); c.put(m & (c.x + c.y < x + yy - 4), hexc('#6fc450')); c.put(b & (((c.x - x) / (9 * s)) ** 2 + ((c.y - yy - 6) / (7 * s)) ** 2 <= 1), hexc('#d8e88a')); c.put((np.abs(c.y - yy + 1.5 * s - ((c.x - x) / 7.0) ** 2 * -0.8) < 0.7) & (np.abs(c.x - x) < 8 * s), K['ink'])
        for d in (-1, 1):
            c.put(np.hypot(c.x - x - d * 7 * s, c.y - yy + 10 * s) <= 2.1 * s, GOLD[0]); c.put(np.hypot(c.x - x - d * 7 * s, c.y - yy + 10 * s) <= 1.0 * s, K['ink'])
        cr = c.poly([(x - 5, yy - 13 * s), (x - 5, yy - 19 * s), (x - 2.5, yy - 15.5 * s), (x, yy - 20 * s), (x + 2.5, yy - 15.5 * s), (x + 5, yy - 19 * s), (x + 5, yy - 13 * s)]); c.put(outline_mask(cr), K['ink']); c.put(cr, GOLD[0]); g.add(cr, LG['gold'], 0.5)
    elif who == 1:                                                     # a bat
        s = pop; fl = 6 * math.sin(t * 10 * math.pi); b = np.hypot((c.x - x) / 1.0, (c.y - yy + 4)) <= 7.5 * s; ears = c.poly([(x - 6 * s, yy - 9 * s), (x - 5 * s, yy - 17 * s), (x - 1 * s, yy - 11 * s)]) | c.poly([(x + 6 * s, yy - 9 * s), (x + 5 * s, yy - 17 * s), (x + 1 * s, yy - 11 * s)]); wings = np.zeros_like(b)
        for d in (-1, 1):
            wings |= c.poly([(x + d * 5 * s, yy - 7 * s), (x + d * 17 * s, yy - 14 * s - fl), (x + d * 29 * s, yy - 6 * s - fl * 0.6), (x + d * 23 * s, yy - 2 * s), (x + d * 19 * s, yy + 3 * s), (x + d * 13 * s, yy - 1 * s), (x + d * 6 * s, yy + 1 * s)])
        c.put(outline_mask(wings), K['ink']); c.put(wings, K['violet2']); c.put(wings & (c.y < yy - 6 - fl * 0.3), K['violet3']); m = b | ears; c.put(outline_mask(m), K['ink']); c.put(m, hexc('#4a3a78')); c.put(m & (c.x < x - 1), hexc('#6d5aa8'))
        for d in (-1, 1):
            e = np.hypot(c.x - x - d * 3 * s, c.y - yy + 5 * s) <= 1.7 * s; c.put(e, eyecol); g.add(e, LW['crimson'], 1.0); c.put(c.poly([(x + d * 2.6 * s - 1, yy - 1 * s), (x + d * 2.6 * s + 1, yy - 1 * s), (x + d * 2.6 * s, yy + 2.5 * s)]), K['white'])
    else:                                                              # a mushroom that can't believe it
        s = pop; st = (np.abs(c.x - x) <= 6 * s + (c.y - yy) * 0.12) & (c.y >= yy - 5 * s) & (c.y <= yy + 13 * s); cap = (((c.x - x) / (17 * s)) ** 2 + ((c.y - yy + 4 * s) / (14 * s)) ** 2 <= 1) & (c.y <= yy - 3 * s); c.put(outline_mask(st | cap), K['ink']); c.put(st, SHEET[1]); c.put(st & (c.x < x), SHEET[0]); c.put(cap, KW['crim3']); c.put(cap & (c.x + c.y < x + yy - 13 * s), KW['crim5'])
        for dx, dy, r in ((-9, -7, 2.3), (0, -12, 2.8), (9, -8, 2.0)):
            c.put(np.hypot(c.x - x - dx * s, c.y - yy - dy * s) <= r * s, K['white'])
        for d in (-1, 1):
            c.put(np.hypot(c.x - x - d * 2.7 * s, c.y - yy - 1 * s) <= 1.5 * s, K['ink'])
        c.put(np.hypot(c.x - x, c.y - yy - 6 * s) <= 1.7 * s, K['ink'])
    if 0 <= age <= 2:                                                  # for an instant it is still what it was
        foe_sigil(c, g, x, y, t, r=13.0 - 3 * age, hit=age)
    for i, h in enumerate(hits):
        for dx, dy in ((-9, 2), (9, 2), (0, -8), (0, 8)):
            smoke(c, f, h, x + dx, y + dy, count=3, life=7, seed=7260 + i * 5 + dx, spread=2.6, rise=0.8, big=1.7, cols=(KG['pink2'] if 'pink2' in KG else PINK[2], PINK[1]))
        burst(c, g, f, h, x, y, PINK, LG['pink'], 7265 + i, arm=20, count=18, reach=25, gravity=0.0)
    finish(c, g, t, 7269, PINK[1], VIO[0], LG['pink']); return c, g


def numeros_locos_frame(f):
    t = f / FRAMES; c, g = blank(); gambling_den(c, g, t); stops = (8, 12, 16); final = ('3', '24', '18'); base = ('6', '8', '6'); cols = ((KW['crim5'], KW['crim3'], LW['crimson']), (GOLD[0], GOLD[1], LG['gold']), (CYA[0], BLUE[1], LB)); fade = f >= 22
    for i, x in enumerate((17, 44, 71)):
        spin = 2 <= f < stops[i]; bob = math.sin((t + i * 0.2) * 2 * math.pi) * 0.8 + (-2 if f == stops[i] else 0); y = 31 + bob; m = (np.abs(c.x - x) <= 11.5) & (np.abs(c.y - y) <= 17) & ~((np.abs(c.x - x) > 10.5) & (np.abs(c.y - y) > 16)); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); c.put(m & (c.y < y - 15.5), GOLD[0]); inn = erode(erode(m)); c.put(inn, hexc('#241c3e')); win = (np.abs(c.x - x) <= 8.5) & (np.abs(c.y - y) <= 9.5); c.put(win, SHEET[1]); c.put(win & (c.y < y - 6), SHEET[2]); c.put(win & (c.y > y + 6), SHEET[2])
        if spin:                                                       # the reel
            off = (f * 7 + i * 3) % 13
            for k in range(-1, 3):
                d = digits(c, str((f + k * 3 + i * 2) % 9 + 1), x, y - 13 + k * 13 + off, 2) & win; c.put(d, cols[i][1]); c.put(shift(d, 0, -2) & win & ~d, cols[i][1], 0.35)
        else:
            txt = base[i] if f < 2 or fade else final[i]; big = 3 if len(txt) == 1 and txt == '3' else 2; d = digits(c, txt, x, y, 3 if len(txt) == 1 else 2) & win; hot = not (f < 2 or fade); (c.put(win, hexc('#1c1730')) if hot else None); c.put(d, cols[i][0] if hot else K['ink']); (g.add(d, cols[i][2], 0.35) if hot else None)
        for s in (-1, 1):
            tr = c.poly([(x - 10.5 * s, y - 2), (x - 10.5 * s, y + 2), (x - 7.5 * s, y)]); c.put(tr, cols[i][0])
        burst(c, g, f, stops[i], x, y, cols[i][:2] + (cols[i][1],), cols[i][2], 7271 + i, arm=15 if i else 9, count=14, reach=15)
    for i, (x, txt) in enumerate(((17, '-'), (44, 'x3'), (71, 'x3'))):
        if stops[i] <= f < 22:
            d = digits(c, txt, x, 56, 2); c.put(dilate(d) & ~d, K['ink']); c.put(d, cols[i][0]); g.add(d, cols[i][2], 0.8)
    finish(c, g, t, 7275, GOLD[0], PINK[1], LG['gold']); return c, g


def magia_salvaje_frame(f):
    t = f / FRAMES; c, g = blank(); nebula(c, g, t); x, y = 44.0, 30.0; q = np.hypot(c.x - x, (c.y - y) * 1.1); th = np.arctan2((c.y - y) * 1.1, c.x - x)
    for k, col, light in ((0, PINK[1], LG['pink']), (1, CYA[1], L['cyan']), (2, GOLD[1], LG['gold']), (3, K['violet3'], L['violet'])):
        arm = (q < 21) & (q > 3) & (((th / (2 * math.pi) + t * 2 + k / 4.0 + q * 0.028) % 1) < 0.13); c.put(arm, col); g.add(arm, light, 0.6)
    core = q < 4.5 + 0.8 * math.sin(t * 8 * math.pi); c.put(dilate(core) & ~core, PINK[0]); c.put(core, K['white']); g.add(dilate(dilate(core)), LG['pink'], 0.9)
    kinds = ('attack', 'skill', 'power')
    for i in range(3):
        a = (f - i * 8) % FRAMES
        if a < 5:
            u = ease_in_out(a / 5.0); type_card(c, g, lerp(-7, x, u), lerp(48, y, u) - math.sin(u * math.pi) * 9, kinds[i], wscale=1 - 0.6 * u, size=1.45 - 0.9 * u, glow=0.4)
        elif 5 <= a < 13:
            u = ease_out((a - 4) / 8.0); k2 = kinds[(i + 1) % 3]; type_card(c, g, lerp(x, 97, u ** 1.4), lerp(y, 45, u) - math.sin(u * math.pi) * 14, k2, wscale=max(0.25, abs(math.cos((a - 5) * 0.8))) if a < 9 else 1.0, size=0.6 + 1.0 * u, glow=0.9)
            for j in range(3):
                wild_sign(c, g, lerp(x, 97, u ** 1.4) - 9 - j * 6, lerp(y, 45, u) - math.sin(u * math.pi) * 14 + (j % 2) * 6 - 3, i * 3 + j + 2, 0.55, 0.9 - 0.2 * j) if a > 6 else None
        burst(c, g, f, (i * 8 + 5) % FRAMES, x, y, PINK, LG['pink'], 7281 + i, arm=18, count=16, reach=22, gravity=0.0)
    finish(c, g, t, 7285, PINK[1], CYA[0], LG['pink']); return c, g


# ---------------------------------------------------------------------------------------- Números Rojos
def slate(c, g, x, y, w, h):
    m = (np.abs(c.x - x) <= w) & (np.abs(c.y - y) <= h); fr = (np.abs(c.x - x) <= w + 2) & (np.abs(c.y - y) <= h + 2); c.put(outline_mask(fr), K['ink']); c.put(fr, hexc('#6b4128')); c.put(fr & (c.y < y - h), hexc('#a8683e')); c.put(m, hexc('#1c2430')); c.put(m & (((c.x * 3 + c.y * 5) % 17) < 1), hexc('#2c3644'))


def shade_hand(c, g, x, y, s=1.0, a=1.0):
    """A lender's gloved hand, palm up, coming from the right: four long fingers, a thumb and a crimson cuff."""
    arm = (c.x >= x + 7 * s) & (np.abs(c.y - y - 1.5 - (c.x - x - 7 * s) * 0.22) <= 3.4 * s + (c.x - x - 7 * s) * 0.05); palm = c.poly([(x - 4 * s, y - 1.5 * s), (x + 9 * s, y - 2.5 * s), (x + 10 * s, y + 5 * s), (x + 2 * s, y + 6 * s), (x - 4 * s, y + 3.5 * s)]); parts = [arm, palm]
    for i in range(3):
        y0 = y + 3.0 * s - i * 1.9 * s; f1 = c.line(x - 3 * s, y0, x - 11 * s + i * 1.2 * s, y0 - 1.0 * s); f2 = c.line(x - 11 * s + i * 1.2 * s, y0 - 1.0 * s, x - 14 * s + i * 1.2 * s, y0 - 4.5 * s); parts.append(dilate(f1 | f2))
    parts.append(dilate(c.line(x + 6 * s, y - 2 * s, x + 1 * s, y - 6.5 * s)))
    for m in parts:
        c.put(outline_mask(m), K['ink'], a); c.put(m, K['violet2'], a); c.put(m & ~shift(m, 0, 1), K['violet4'], a); c.put(m & ~shift(m, 0, -1), K['violet1'], a); g.add(m & ~shift(m, 0, 1), L['violet'], 0.5 * a)
    cuff = (np.abs(c.x - x - 15 * s) <= 2.4) & (np.abs(c.y - y - 3.2) <= 6.0 * s); c.put(outline_mask(cuff), K['ink'], a); c.put(cuff, KW['crim2'], a); c.put(cuff & (c.x < x + 15 * s), KW['crim4'], a); c.put(cuff & (np.abs(c.y - y - 3.2) < 1), GOLD[0], a)


def fiado_frame(f):
    t = f / FRAMES; c, g = blank(); vault(c, g, t); inn = ease_in_out(min(1.0, f / 5.0)) if f < 13 else 1 - ease_in_out(min(1.0, (f - 13) / 6.0)); x = lerp(98, 58, inn); y = 25.0; slate(c, g, 23, 42, 17, 13)
    for i in range(2):                                                 # two red ones, written down
        b = 9 + i * 4; a = f - b; px = 15 + i * 16
        if a < 0 or f >= 23:
            red_drop(c, g, px, 42, 1.9, 0.0)
        else:
            red_drop(c, g, px, 42, 1.9 + (0.5 if a < 2 else 0), 1.0 if a > 2 else 1.5)
        burst(c, g, f, b, px, 42, DEBT, LW['crimson'], 7291 + i, arm=10, count=10, reach=10)
    shade_hand(c, g, x, y + 4, 1.15)
    for i in range(2):                                                 # and two that shine, on her side
        b = 6 + i * 4; a = f - b; hx, hy = x + 1 + i * 7, y - 5
        if a < 0:
            mana_drop(c, g, hx, hy, 1.7, 1.2)
        elif f < 23:
            u = ease_out(min(1.0, a / 5.0)); mana_drop(c, g, lerp(58 + i * 7, 14 + i * 17, u), lerp(20, 15, u) - math.sin(u * math.pi) * 7, 1.7 + 0.5 * u, 1.4)
        burst(c, g, f, b + 5, 14 + i * 17, 15, BLUE, LB, 7295 + i, arm=13, count=12, reach=13)
    finish(c, g, t, 7299, KW['crim4'], BLUE[0], LW['crimson']); return c, g


def intereses_frame(f):
    t = f / FRAMES; c, g = blank(); vault(c, g, t); n = min(5, f // 3 + 1) if f < 20 else max(0, 5 - (f - 19) * 2); fire = 15; fx, fy = 72.0, 25.0; grow = min(1.0, n / 5.0); foe_sigil(c, g, fx, fy, t, r=9.0, hit=f - 18 if f >= 18 else -99)
    for i in range(5):
        a = f - i * 3; red_drop(c, g, 12 + i * 11, 55, 1.6 + (0.6 if 0 <= a < 2 else 0), 1.0 if i < n else 0.0)
        if 0 <= a <= 3 and f < fire:                                   # each one feeds the bolt
            beam(c, g, 12 + i * 11, 51, 22, 26, DEBT, LW['crimson'], 1 - a / 4.0)
        burst(c, g, f, i * 3, 12 + i * 11, 55, DEBT, LW['crimson'], 7301 + i, arm=8, count=8, reach=8)
    bx, by = 22.0, 25.0; r = 3.0 + 9.0 * grow
    if f >= fire:
        u = min(1.0, (f - fire + 1) / 3.0); bx = lerp(22, fx, u); r = 12.0
    if f < 18:
        q = np.hypot(c.x - bx, c.y - by); m = q <= r; c.put(outline_mask(m), K['ink']); c.put(m, KW['crim2']); c.put(q <= r * 0.8, KW['crim3']); c.put(q <= r * 0.55, KW['crim5']); c.put(q <= r * 0.28, K['white']); g.add(dilate(m), LW['crimson'], 0.5 + 0.5 * grow)
        for k in range(3):
            an = t * 6 * math.pi + k * 2.09; ox, oy = bx + math.cos(an) * (r + 3), by + math.sin(an) * (r + 3) * 0.6; m = c.disc(ox, oy, 1.4); c.put(m, GOLD[0]); g.add(m, LG['gold'], 0.8)
        if f >= fire:
            for k in range(8):
                m = c.disc(bx - 5 - k * 4, by, r * (0.8 - k * 0.09)); c.put(m & (np.hypot(c.x - bx, c.y - by) > r), KW['crim3'], 0.75 - k * 0.08); g.add(m, LW['crimson'], 0.4)
    burst(c, g, f, 18, fx, fy, (K['white'], KW['crim5'], KW['crim3']), LW['crimson'], 7311, arm=27, count=28, reach=30)
    if f == 18:
        shake(c, g, 2, 0)
    finish(c, g, t, 7312, KW['crim4'], GOLD[0], LW['crimson']); return c, g


def numeros_rojos_frame(f):
    t = f / FRAMES; c, g = blank(); vault(c, g, t); x, y = 44.0, 33.0; r = 25.0; q = np.hypot(c.x - x, c.y - y); th = np.arctan2(c.y - y, c.x - x); up = c.y <= y + 1; v = f / 5.0 * 1.0 if f < 5 else 1.0; level = 3 - min(6.0, f * 6 / 17.0) if f < 18 else -3 + 6 * ease_in_out((f - 17) / 6.5)                                        # 3 .. -3
    d = (q <= r) & up; c.put(outline_mask(d), K['ink']); c.put(d, GOLD[2]); c.put(d & (q > r - 1.5), GOLD[0]); i = (q <= r - 3) & up; c.put(i, hexc('#1c1730')); arc = (q <= r - 4) & (q >= r - 10) & up; c.put(arc & (c.x > x), BLUE[2]); c.put(arc & (c.x <= x), KW['crim1']); na = -math.pi / 2 + level / 3.0 * 1.25; lit = arc & ((c.x > x) if level >= 0 else (c.x <= x)) & (np.abs(th + math.pi / 2) <= abs(na + math.pi / 2) + 0.03); c.put(lit, BLUE[1] if level >= 0 else KW['crim4']); g.add(lit, LB if level >= 0 else LW['crimson'], 0.9)
    for k in range(-3, 4):
        a = -math.pi / 2 + k / 3.0 * 1.25; c.put(c.line(x + math.cos(a) * (r - 11), y + math.sin(a) * (r - 11), x + math.cos(a) * (r - 4), y + math.sin(a) * (r - 4)), K['white'] if k == 0 else K['ink'])
    j = 0.05 * (1 if f % 2 else -1) if level < 0 else 0; nl = c.line(x, y, x + math.cos(na + j) * (r - 6), y + math.sin(na + j) * (r - 6)); c.put(dilate(nl) & ~nl & i, K['ink']); c.put(nl, K['white']); c.put(c.disc(x, y, 2.6), GOLD[0]); c.put(c.disc(x, y, 1.1), K['ink']); bar = c.rect(15, 35, 73, 37); c.put(outline_mask(bar), K['ink']); c.put(bar, GOLD[2]); c.put(c.rect(15, 35, 73, 35), GOLD[0])
    for k in range(3):                                                 # her row, and the one below zero
        have = level > k + 0.02; mana_drop(c, g, 52 + k * 11, 48, 1.7) if have else None; m = (np.abs(c.x - 52 - k * 11) / 4.4 + np.abs(c.y - 48) / 7.1); o = np.abs(m - 1) < 0.16; (c.put(o, BLUE[2], 0.7) if not have else None); owe = level < -k - 0.02; red_drop(c, g, 36 - k * 11, 48, 1.7, 1.0 if owe else 0.0)
    for k, b in enumerate((9, 12, 15)):
        burst(c, g, f, b, 36 - k * 11, 48, DEBT, LW['crimson'], 7321 + k, arm=11, count=11, reach=11)
    dsp = digits(c, str(abs(int(round(level)))) if level >= -0.4 else '-' + str(abs(int(round(level)))), x, 58, 2); c.put(dilate(dsp) & ~dsp, K['ink']); c.put(dsp, BLUE[0] if level > -0.4 else KW['crim5']); g.add(dsp, LB if level > -0.4 else LW['crimson'], 0.8); finish(c, g, t, 7325, KW['crim4'], BLUE[0], LW['crimson']); return c, g


def embargo_frame(f):
    t = f / FRAMES; c, g = blank(); vault(c, g, t); hit = 8; foes = ((14, 17), (44, 12), (74, 17)); lx, ly, _ = sheet(c, g, 44, 48, 19, 12, 0.0, 0.2)
    for i in range(3):
        sx, sy = foes[i]; foe_sigil(c, g, sx, sy, t + i * 0.2, r=7.0, hit=f - 13 - i if f >= 13 + i else -99)
    for i in range(2):
        writing(c, g, lx, ly, -6 + i * 4, 'red', 0.8, 0.0, 14, i)
    for i in range(3):                                                 # the red ones she owed go to them
        px, py = 33 + i * 11, 48; a = f - hit
        if a < 0 or f >= 22:
            red_drop(c, g, px, py + 3, 1.4, 1.0 if f < 22 else 0.5)
        else:
            u = min(1.0, max(0.0, (a - i) / 5.0)); sx, sy = foes[i]
            if u < 1:
                for j in range(6):
                    v = max(0.0, u - j * 0.07); mx, my = lerp(px, sx, v), lerp(py, sy, v) - math.sin(v * math.pi) * 6; m = c.disc(mx, my, 2.8 - 0.4 * j); c.put(m, KW['crim5'] if j == 0 else KW['crim3']); g.add(m, LW['crimson'], 0.9 - 0.12 * j)
        burst(c, g, f, 13 + i, *foes[i], CRIM, LW['crimson'], 7331 + i, arm=17, count=16, reach=17)
    a = f - hit; z = lerp(2, 38, max(0.0, min(1.0, (f - 4) / 4.0)) ** 2) if f < hit else 38 if a < 3 else lerp(38, 2, ease_in_out(min(1.0, (a - 2) / 8.0)))
    st = (np.abs(c.x - 44) <= 3.2) & (c.y >= z - 16) & (c.y <= z - 6); kn = np.hypot(c.x - 44, c.y - z + 18) <= 5; bs = (np.abs(c.x - 44) <= 10) & (c.y > z - 6) & (c.y <= z + 1); m = st | kn | bs; c.put(outline_mask(m), K['ink']); c.put(st | kn, hexc('#7a4a30')); c.put((st | kn) & (c.x < 43), hexc('#b9774a')); c.put(bs, GOLD[1]); c.put(bs & (c.y < z - 4), GOLD[0]); c.put(bs & (c.y > z), GOLD[2])
    if a >= 0 and f < 22:                                              # the seal it leaves
        w = np.hypot(c.x - 44, (c.y - 48)) <= 7.5; o = 1.0 if f < 20 else 0.5
        if z < 34:
            c.put(outline_mask(w), K['ink'], o); c.put(w, KW['crim2'], o); c.put(np.hypot(c.x - 44, c.y - 48) <= 5.4, KW['crim4'], o); x1 = c.line(41, 45, 47, 51) | c.line(47, 45, 41, 51); c.put(x1, K['white'], o)
    burst(c, g, f, hit, 44, 41, GOLD, LG['gold'], 7335, arm=20, count=20, reach=20)
    if f == hit:
        shake(c, g, 0, 2)
    finish(c, g, t, 7336, KW['crim4'], GOLD[0], LW['crimson']); return c, g


def bancarrota_frame(f):
    t = f / FRAMES; c, g = blank(); vault(c, g, t); x, y = 44.0, 27.0; n = min(9, int(f / 2.0) + 1) if f < 20 else max(0, 9 - (f - 19) * 2); danger = n / 9.0; jx = (1 if f % 2 else -1) if n >= 8 else 0
    halo = c.disc(x, y, 15); g.add(halo, LW['crimson'], 0.14 + 0.4 * danger); sx = x + jx; col = (hexc('#d8c8b8'), hexc('#f6ecdc')) if danger < 0.7 else (KW['crim4'], KW['crim5'])
    top = (((c.x - sx) / 10.0) ** 2 + ((c.y - y + 2) / 9.0) ** 2) <= 1; jaw = (np.abs(c.x - sx) <= 6) & (c.y >= y + 3) & (c.y <= y + 10 + (1 if n >= 9 and f % 2 else 0)); m = top | jaw; c.put(outline_mask(m), K['ink']); c.put(m, col[0]); c.put(m & (c.x + c.y < sx + y - 1), col[1])
    for s in (-1, 1):
        e = np.hypot((c.x - sx - s * 4) / 1.05, c.y - y + 0.5) <= 3.1; c.put(e, K['ink']); p = np.hypot(c.x - sx - s * 4, c.y - y + 0.5) <= 0.8 + 1.0 * danger; c.put(p, KW['crim4'], min(1.0, danger * 1.5)); g.add(p, LW['crimson'], 1.6 * danger)
    c.put(c.poly([(sx - 1.6, y + 5), (sx + 1.6, y + 5), (sx, y + 2.2)]), K['ink'])
    for k in range(-2, 3):
        c.put(c.rect(int(sx + k * 2.5), int(y + 7), int(sx + k * 2.5), int(y + 10)), K['ink'])
    for i in range(9):                                                 # nine lamps; there is no tenth
        a = math.pi * (0.86 + 1.28 * i / 8.0); red_drop(c, g, x + math.cos(a) * 25, y + 3 + math.sin(a) * 23, 1.35 + (0.5 if i == n - 1 and f < 20 else 0), 1.0 if i < n else 0.0)
    rng = np.random.default_rng(7341)
    for i in range(16):                                                # and all this mana, for nothing
        s = rng.choice((-1, 1)); b = rng.integers(0, 24); a = (f - b) % 24; vx, vy = s * rng.uniform(0.9, 2.9), -rng.uniform(1.6, 3.4)
        if a < 16:
            px, py = x + vx * a, 47 + vy * a + 0.21 * a * a
            if py < 60:
                mana_drop(c, g, px, py, 1.15 + 0.3 * rng.random(), 1.1)
    bag = (((c.x - x) / 14.0) ** 2 + ((c.y - 57) / 9.0) ** 2) <= 1; nk = (np.abs(c.x - x) <= 7 + (48 - c.y) * 0.8) & (c.y >= 45) & (c.y <= 49); c.put(outline_mask(bag | nk), K['ink']); c.put(bag, hexc('#6b4128')); c.put(bag & (c.x + c.y < x + 54), hexc('#a8683e')); c.put(nk, hexc('#8a5636')); tie = (np.abs(c.y - 49.5) < 0.9) & (np.abs(c.x - x) <= 7.5); c.put(tie, GOLD[0]); g.add(nk, LB, 0.7)
    if n >= 9 and f < 20:
        ring(c, g, x, y, 17 + (f % 3) * 3, KW['crim5'], LW['crimson'], 0.8, 0.8)
    burst(c, g, f, 17, x, y, DEBT, LW['crimson'], 7345, arm=22, count=16, reach=26, gravity=0.0); finish(c, g, t, 7346, KW['crim4'], BLUE[0], LW['crimson']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v)}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
