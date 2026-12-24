"""Animated pixel-art illustrations for the strategy cards (Domain StrategyContent; 88x64, 24 frames at 12 fps, seamless loop), third
part: the warrior's Arsenal (her Armas) and Martirio (the Heridas). A Herida is always the same card: crimson, with an open cut.
  lanza_larga            Lanza Larga (la mitad del daño va a otro): the spear goes through one sigil and its light reaches the one behind.
  hacha_de_verdugo       Hacha de Verdugo (Ataques de 2 o más: +6): two crystals light the great axe and it comes down.
  mangual                Mangual (golpean una vez más por 3): the ball goes round, hits, comes back and hits again.
  guadana                Guadaña (lo que sobra pasa a otro y robas 1): the cut goes on after the first sigil falls and a card comes with it.
  cambiar_de_arma        Cambiar de Arma (la vieja vuela: 10): the sword flies at a sigil while the axe drops into its place.
  maestra_de_armas       Maestra de Armas (todas a la vez): her four weapons circle a crest and strike one after another.
  golpe_imprudente       Golpe Imprudente (14; 1 Herida al descarte): a slash that is far too big, and the Herida it leaves behind.
  tragarse_el_dolor      Tragarse el Dolor (+1 de maná; 2 Heridas): the cup swallows two Heridas and a crystal rises from it.
  costuras               Costuras (agota tus Heridas: escudo y cartas): a needle of gold sews a cut shut and it hardens into a shield.
  orgullo_de_cicatrices  Orgullo de Cicatrices (robas una Herida: +1 de Fuerza): each new scar on the breastplate lights up in chevrons.
  dolor_util             Dolor Útil (tus Heridas hacen 9 al azar): Heridas fold into darts and fly at whoever is there.
  el_martirio            El Martirio (5 a todos por cada Herida): a pierced heart lets go of every blade in it at once.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask, crescent
from mage_art import sparks, ellipse_ring
from warrior_art import shake
from rogue_pool_art import mana_drop
from rogue_pool_art_2 import card_mask
from rogue_pool_art_3 import slash_line, discard_pile
from rogue_pool_art_5 import type_card
from warrior_pool_art import foe_sigil, KW, LW, shield, sword, blood_drop, splash, life_heart, armory, contact_shadow, crimson_field
from warrior_pool_art_2 import chalice, helm, arena_night, blood_altar, rampart_night
from warrior_pool_art_3 import cuirass, order_hall, red_chapel
from warrior_pool_art_4 import ward_n, weapon_field, gallows_hill, ruined_cathedral
from mage_pool_art import KG, LG, lerp, smoke
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB
from unique_art_3 import chevron
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from strategy_art import SILVER, LSILVER

BLOOD = (KW['crim1'], KW['crim3'], KW['crim5'], K['white'])
WOOD = (hexc('#c98a55'), hexc('#8a5636'), hexc('#4a2c20'))


def axes(c, x, y, ang):
    """Local axes of a thing held at (x, y): u along ang, v to its right."""
    ux, uy = math.cos(ang), math.sin(ang); dx, dy = c.x - x, c.y - y; return dx * ux + dy * uy, -dx * uy + dy * ux


def metal(c, g, m, v, hot=0.0, ghost=None, a=1.0):
    """Paints a blade: ink rim, steel with its light on the v < 0 side; hot turns it to her crimson; ghost = (colours, light) for a spectral one."""
    if ghost:
        cols, light = ghost; c.put(outline_mask(m), cols[2], a * 0.8); c.put(m, cols[1], a * 0.55); c.put(m & ~erode(m), cols[0], a); g.add(m, light, 0.45 * a); return
    c.put(outline_mask(m), K['ink'], a); c.put(m, SILVER[2], a); c.put(m & (v < 0.6), SILVER[1], a); c.put(m & ~shift(m, 1, 1), SILVER[0], a)
    if hot > 0:
        e = m & ~erode(m); c.put(m, KW['crim3'], 0.45 * hot * a); c.put(e, KW['crim5'], hot * a); g.add(m, LW['crimson'], 0.8 * hot * a)


def wood(c, g, m, u, ghost=None, a=1.0):
    if ghost:
        cols, light = ghost; c.put(m, cols[1], a * 0.8); g.add(m, light, 0.4 * a); return
    c.put(outline_mask(m), K['ink'], a); c.put(m, WOOD[1], a); c.put(m & ~shift(m, 0, 1), WOOD[0], a); c.put(m & (np.floor(u) % 6 == 0), WOOD[2], a)


def lance(c, g, x, y, ang, hot=0.0, ghost=None, s=1.0, a=1.0, back=22):
    """The long spear; (x, y) = where the head meets the haft."""
    u, v = axes(c, x, y, ang); u, v = u / s, v / s; h = (u >= -back) & (u <= 1) & (np.abs(v) <= 1.1); wood(c, g, h, u, ghost, a); b = (u >= 0) & (u <= 15) & (np.abs(v) <= np.where(u < 4, 1.2 + u * 0.75, 4.2 * (15 - u) / 11.0)); metal(c, g, b, v, hot, ghost, a); (c.put(b & (np.abs(v) < 0.6), SILVER[2], a) if not ghost else None)
    if not ghost:
        t = (u >= -5) & (u <= -1) & (np.abs(v) <= 2.0 + 0.7 * np.sin(u * 2)); c.put(outline_mask(t), K['ink'], a); c.put(t, KW['crim3'], a); c.put((u >= -1) & (u <= 0.6) & (np.abs(v) <= 1.9), GOLD[1], a)


def headsman(c, g, x, y, ang, hot=0.0, ghost=None, s=1.0, a=1.0, back=26):
    """The executioner's axe: one broad blade with a crescent edge on the v > 0 side; (x, y) = the head on the haft."""
    u, v = axes(c, x, y, ang); u, v = u / s, v / s; h = (u >= -back) & (u <= 7) & (np.abs(v) <= 1.3); wood(c, g, h, u, ghost, a); b = (v >= 0.5) & (v <= 13) & (np.abs(u) <= 3.2 + 6.8 * (np.clip(v, 0, 13) / 13.0) ** 1.6) & (np.hypot(u, v - 1.5) <= 12.5); bk = (v <= -0.5) & (v >= -5) & (np.abs(u) <= 2.6 * (5 + v) / 5.0 + 0.6); m = b | bk; metal(c, g, m, -u, 0.0, ghost, a)
    e = b & (np.hypot(u, v - 1.5) > 10.2)
    if not ghost:
        c.put(e, SILVER[0], a); c.put((np.hypot(u, v - 5) < 1.6), K['ink'], a); c.put((np.hypot(u, v - 5) < 0.9), KW['crim4'], a); c.put((np.abs(v) <= 2.0) & (np.abs(u) <= 3.4), GOLD[1], a); c.put((np.abs(v) <= 2.0) & (np.abs(u + 2.8) <= 0.6), GOLD[0], a)
    if hot > 0:
        c.put(e, KW['crim5'], hot * a); g.add(b, LW['crimson'], 0.9 * hot * a)


def flail(c, g, x, y, ang, bx, by, ghost=None, s=1.0, a=1.0, hot=0.0, back=9):
    """The mangual: a short haft at (x, y) along ang, a chain and a spiked ball at (bx, by)."""
    u, v = axes(c, x, y, ang); h = (u >= -back * s) & (u <= 13 * s) & (np.abs(v) <= 1.4 * s); wood(c, g, h, u, ghost, a); tx, ty = x + math.cos(ang) * 13 * s, y + math.sin(ang) * 13 * s; n = 7
    for i in range(n):
        w = (i + 0.5) / n; px, py = lerp(tx, bx, w), lerp(ty, by, w) + math.sin(w * math.pi) * 2.0 * s; m = c.disc(px, py, 1.4 * s) & ~c.disc(px, py, 0.5 * s); c.put(dilate(m) & ~m, K['ink'], a) if not ghost else None; c.put(m, SILVER[1] if not ghost else ghost[0][0], a)
    b = np.hypot(c.x - bx, c.y - by) <= 4.6 * s; sp = np.zeros_like(b)
    for k in range(8):
        an = k * math.pi / 4 + ang; sp |= c.poly([(bx + math.cos(an + 0.42) * 4 * s, by + math.sin(an + 0.42) * 4 * s), (bx + math.cos(an - 0.42) * 4 * s, by + math.sin(an - 0.42) * 4 * s), (bx + math.cos(an) * 8 * s, by + math.sin(an) * 8 * s)])
    metal(c, g, b | sp, (c.x - bx) + (c.y - by), hot, ghost, a); (c.put(np.hypot(c.x - bx + 1.4 * s, c.y - by + 1.4 * s) <= 1.4 * s, K['white'], a) if not ghost else None)


def reaper(c, g, x, y, ang, hot=0.0, ghost=None, s=1.0, a=1.0, back=30):
    """The scythe: (x, y) = the top of the haft; its blade curves away on the v > 0 side."""
    u, v = axes(c, x, y, ang); u, v = u / s, v / s; h = (u >= -back) & (u <= 2) & (np.abs(v) <= 1.2); gr = (np.abs(u + back * 0.55) <= 1.2) & (v >= 0) & (v <= 5); wood(c, g, h | gr, u, ghost, a); w = np.clip(v / 24.0, 0, 1); mid = -9.5 * w ** 1.7; b = (v >= -2) & (v <= 24) & (u - mid <= 1.8 - 1.0 * w) & (u - mid >= -5.4 * (1 - w) ** 0.6 - 0.3); metal(c, g, b, -(u - mid) - 2.6, hot, ghost, a)
    if not ghost:
        c.put((np.abs(v) <= 2.1) & (np.abs(u + 1) <= 3.0), GOLD[1], a)


def wound(c, g, x, y, s=1.0, ang=0.0, w=1.0, lit=0.3, a=1.0, sewn=0.0):
    """A Herida: a crimson card with an open cut; sewn 0..1 = how much of the cut is stitched in gold."""
    co, si = math.cos(ang), math.sin(ang); dx, dy = c.x - x, c.y - y; lx, ly = (dx * co + dy * si) / s / max(0.12, w), (-dx * si + dy * co) / s; m = (np.abs(lx) <= 4.8) & (np.abs(ly) <= 7) & ~((np.abs(lx) > 3.9) & (np.abs(ly) > 6.1)); c.put(outline_mask(m), K['ink'], a); c.put(m, KW['crim1'], a); i = (np.abs(lx) <= 3.8) & (np.abs(ly) <= 6); c.put(i, hexc('#5a1020'), a); c.put(m & (ly < -6), KW['crim3'], a); q = lx * 0.72 + ly * 0.5; p = -lx * 0.5 + ly * 0.72; cut = (np.abs(p) <= 4.9) & (np.abs(q) <= 1.25 * np.clip(1 - (p / 5.2) ** 2, 0, 1)); c.put(dilate(cut) & i, K['ink'], a); c.put(cut & i, KW['crim4'], a); c.put(cut & i & (np.abs(q) < 0.45), KW['crim5'], a); g.add(cut & i, LW['crimson'], lit * 1.4 * a); g.add(m, LW['crimson'], 0.12 * a)
    if sewn > 0:
        st = i & (np.abs(q) <= 2.4) & ((np.floor(p * 1.1 + 40) % 2) == 0) & (p < -5 + 10.5 * sewn); c.put(st, GOLD[0], a); g.add(st, LG['gold'], 0.8 * a)


# ---------------------------------------------------------------------------------------- Arsenal
def lanza_larga_frame(f):
    t = f / FRAMES; c, g = blank(); crimson_field(c, g, t); hit, far = 9, 12; x1, x2, y = 50.0, 76.0, 31.0; th = -7 * ease_in_out(min(1.0, f / 6.0)) if f < 7 else -7 + 43 * ease_out((f - 6) / 3.0) if f < 10 else 36 - 36 * ease_in_out(min(1.0, max(0.0, (f - 15) / 8.0)))
    foe_sigil(c, g, x2, y, t + 0.3, r=8.0, hit=f - far if f >= far else -99); foe_sigil(c, g, x1, y, t, r=9.0, hit=f - hit if f >= hit else -99); lance(c, g, 20 + th, y + 1, 0.0, hot=1.0 if 8 <= f <= 14 else 0.0, s=1.25, back=40)
    if 8 <= f <= 11:
        for i in range(4):
            yy = int(y) - 6 + i * 4; l = c.rect(4 + (i * 7) % 11, yy, 26 + (i * 5) % 9, yy); c.put(l, KW['crim5'], 0.7); g.add(l, LW['crimson'], 0.6)
    if hit <= f <= far + 1:                                            # half of it does not stop there
        u = min(1.0, (f - hit + 1) / 3.0); beam(c, g, x1, y, lerp(x1, 86, u), y, (K['white'], KW['crim5'], KW['crim3']), LW['crimson'], 1.0, 2); beam(c, g, x1, y - 4, lerp(x1, 84, u), y - 1, (KW['crim5'], KW['crim4'], KW['crim2']), LW['crimson'], 0.7); beam(c, g, x1, y + 4, lerp(x1, 84, u), y + 1, (KW['crim5'], KW['crim4'], KW['crim2']), LW['crimson'], 0.7)
    burst(c, g, f, hit, x1, y, CRIM, LW['crimson'], 7401, arm=20, count=20, reach=20); burst(c, g, f, far, x2, y, CRIM, LW['crimson'], 7402, arm=14, count=14, reach=14)
    if f == hit:
        shake(c, g, 1, 0)
    finish(c, g, t, 7403, KW['crim4'], GOLD[0], LW['crimson']); return c, g


def hacha_de_verdugo_frame(f):
    t = f / FRAMES; c, g = blank(); gallows_hill(c, g, t, 0.0); hit = 13; bx, by = 26.0, 52.0; foe_sigil(c, g, bx, by - 8, t, r=8.0, hit=f - hit if f >= hit else -99); blk = c.poly([(bx - 12, 63), (bx - 10, by), (bx + 10, by), (bx + 12, 63)]); c.put(outline_mask(blk), K['ink']); c.put(blk, WOOD[2]); c.put(blk & (c.y < by + 2), WOOD[0]); c.put(blk & (((c.x + 3) % 5) < 1) & (c.y > by + 2), hexc('#2c1a16'))
    up = ease_in_out(min(1.0, f / 9.0)); a0, a1, a2 = -1.45, -1.12, -2.72; ang = lerp(a0, a1, up) if f < 10 else lerp(a1, a2, min(1.0, (f - 9) / 4.0) ** 2.2) if f <= hit else a2 if f < 18 else lerp(a2, a0, ease_in_out((f - 17) / 7.0)); px, py = 59.0, 58.0; s = 1.3; hx, hy = px + math.cos(ang) * 33, py + math.sin(ang) * 33; hot = 0.0 if f < 4 else 0.45 if f < 7 else 1.0 if f < 19 else 0.0
    if 10 <= f <= hit + 1:                                             # the arc of the fall
        for k in range(16):
            b = ang + k * 0.075
            if b < a1:
                for r in (36, 40, 44):
                    m = c.disc(px + math.cos(b) * r, py + math.sin(b) * r, 1.9 - k * 0.09); c.put(m, KW['crim4'] if r < 44 else KW['crim5'], 0.85 - k * 0.05); g.add(m, LW['crimson'], 0.7 - k * 0.04)
    headsman(c, g, hx, hy, ang, hot=hot, s=s, back=27); c.put((np.hypot(c.x - px, c.y - py) <= 3) & False, K['ink'])
    for i in range(2):                                                 # two crystals or more
        b = 3 + i * 3; a = f - b; mx, my = 12 + i * 11, 11.0
        if a < 0 or f >= 21:
            mana_drop(c, g, mx, my, 1.7, 1.0)
        elif a < 4:
            u = a / 4.0; mana_drop(c, g, lerp(mx, hx, u), lerp(my, hy, u), 1.7 * (1 - 0.6 * u), 1.6)
        burst(c, g, f, b + 4, hx, hy, BLUE, LB, 7411 + i, arm=12, count=10, reach=12)
    burst(c, g, f, hit, bx, by - 5, CRIM, LW['crimson'], 7413, arm=28, count=28, reach=26); sparks(c, g, f, hit, bx, by, 7414, 16, (1.2, 3.2), 7, WARM, LG['gold'], gravity=0.3, spread=(math.pi * 1.1, math.pi * 1.9))
    if f in (hit, hit + 1):
        shake(c, g, 0, 2 if f == hit else -1)
    finish(c, g, t, 7415, KW['crim4'], BLUE[0], LW['crimson']); return c, g


def mangual_frame(f):
    t = f / FRAMES; c, g = blank(); arena_night(c, g, t); hits = (8, 14); fx, fy = 65.0, 33.0; px, py = 20.0, 50.0; ang = -0.85 + 0.16 * math.sin(t * 2 * math.pi); tx, ty = px + math.cos(ang) * 16, py + math.sin(ang) * 16; foe_sigil(c, g, fx, fy, t, r=11.0, hit=last_hit(f, hits)); R = 17.0
    if f < 6:
        a = -math.pi * 0.5 - (6 - f) * 1.15; bx, by = tx + math.cos(a) * R, ty + math.sin(a) * R * 0.85
    elif f <= 8:
        u = (f - 5) / 3.0; bx, by = lerp(tx, fx - 6, u), lerp(ty - 15, fy, u) - math.sin(u * math.pi) * 5
    elif f <= 11:
        u = ease_out((f - 8) / 3.0); bx, by = lerp(fx - 6, 45, u), lerp(fy, 14, u)
    elif f <= 14:
        u = ((f - 11) / 3.0) ** 1.6; bx, by = lerp(45, fx - 5, u), lerp(14, fy - 3, u)
    elif f <= 18:
        u = ease_in_out((f - 14) / 4.0); bx, by = lerp(fx - 5, tx + 15, u), lerp(fy - 3, ty + 12, u)
    else:
        a = lerp(0.68, -math.pi * 0.5 - 6 * 1.15 + 2 * math.pi, ease_in_out((f - 18) / 6.0)); bx, by = tx + math.cos(a) * (R + 2 * (24 - f) / 6), ty + math.sin(a) * R * 0.9
    if f < 6:
        for k in range(12):
            b = -math.pi * 0.5 - (6 - f) * 1.15 - k * 0.12; m = c.disc(tx + math.cos(b) * R, ty + math.sin(b) * R * 0.85, 2.4 - k * 0.17); c.put(m, SILVER[1], 0.7 - 0.05 * k)
    flail(c, g, px, py, ang, bx, by, s=1.35, hot=0.8 if f in (7, 8, 13, 14) else 0.0); burst(c, g, f, 8, fx - 3, fy, WARM, LG['gold'], 7421, arm=25, count=24, reach=25); burst(c, g, f, 14, fx - 3, fy - 2, CRIM, LW['crimson'], 7422, arm=17, count=16, reach=17)
    for i in range(3):                                                 # and three more
        a = f - 14 - i
        if 0 <= a <= 5:
            m = c.disc(74 + i * 5, 15 - a * 0.6, 2.2); c.put(outline_mask(m), K['ink']); c.put(m, KW['crim4']); g.add(m, LW['crimson'], 0.9)
    if f in hits:
        shake(c, g, 2 if f == 8 else 1, 0)
    finish(c, g, t, 7423, GOLD[0], KW['crim4'], LG['gold']); return c, g


def guadana_frame(f):
    t = f / FRAMES; c, g = blank(); weapon_field(c, g, t); h1, h2 = 7, 11; x1, y1, x2, y2 = 45.0, 32.0, 72.0, 24.0; gone = 7 <= f < 21
    if not gone:
        foe_sigil(c, g, x1, y1, t, r=8.5, a=1.0 if f < 7 else (f - 20) / 4.0)
    else:
        a = f - h1
        if a < 7:                                                      # it falls in two
            for s in (-1, 1):
                c2, g2 = blank(); foe_sigil(c2, g2, x1, y1, t, r=8.5, hit=min(4, a)); m = (c2.px[..., 3] > 0.5) & (s * ((c.y - y1) + (c.x - x1) * 0.35) > 0); dy, dx = s * a, a * 1; mm = np.roll(np.roll(m, dy, 0), dx, 1) & (c.B > a / 8.0); src = np.roll(np.roll(c2.px, dy, 0), dx, 1); gs = np.roll(np.roll(g2.px, dy, 0), dx, 1); c.px[mm] = src[mm]; g.px[mm, :3] += gs[mm, :3]
    foe_sigil(c, g, x2, y2, t + 0.4, r=8.0, hit=f - h2 if f >= h2 else -99); px, py = 14.0, 60.0; w = 0.0 if f < 4 else ease_out(min(1.0, (f - 3) / 4.0)) if f < 14 else 1 - ease_in_out((f - 13) / 11.0); ang = lerp(-1.95, -0.62, w) - (0.12 * min(1.0, f / 4.0) if f < 4 else 0.12 * (1 - w)); hx, hy = px + math.cos(ang) * 40, py + math.sin(ang) * 40
    reaper(c, g, hx, hy, ang, hot=1.0 if 5 <= f <= 11 else 0.0, s=1.1, back=38)
    if 5 <= f <= 13:                                                   # what is left over keeps going
        u = (f - 4) / 9.0; cx = lerp(30, 92, u); a = 1.0 if f < 11 else 0.7
        for k in range(15):
            b = -1.25 + k * 0.18; r = 19.0; w2 = 3.2 * math.sin((k + 0.5) / 15 * math.pi); px2, py2 = cx - 16 + math.cos(b) * r, lerp(36, 24, u) + math.sin(b) * r; m = c.disc(px2, py2, w2); c.put(dilate(m) & ~m, KW['crim2'], 0.6 * a); c.put(m, KW['crim4'], a); c.put(c.disc(px2 + 0.8, py2, w2 * 0.5), K['white'], a); g.add(m, LW['crimson'], 0.8 * a)
    burst(c, g, f, h1, x1, y1, CRIM, LW['crimson'], 7431, arm=20, count=20, reach=20); burst(c, g, f, h2, x2, y2, CRIM, LW['crimson'], 7432, arm=16, count=16, reach=16)
    a = f - 10
    if 0 <= a <= 11:
        u = ease_out(min(1.0, a / 5.0)); type_card(c, g, lerp(x1, 48, u), lerp(y1, 15, u), 'attack', wscale=max(0.2, abs(math.cos(a * 0.8))) if a < 5 else 1.0, size=0.6 + 0.65 * u, glow=0.7, alpha=1.0 if a < 9 else 0.5)
    finish(c, g, t, 7433, KW['crim4'], K['violet3'], LW['crimson']); return c, g


def cambiar_de_arma_frame(f):
    t = f / FRAMES; c, g = blank(); armory(c, g, t); fx, fy = 74.0, 20.0; go, hit, land = 5, 9, 11; foe_sigil(c, g, fx, fy, t, r=9.0, hit=f - hit if f >= hit else -99); x, y = 27.0, 45.0; ped = c.poly([(x - 17, 63), (x - 14, 53), (x + 14, 53), (x + 17, 63)]); c.put(outline_mask(ped), K['ink']); c.put(ped, STONE[1]); c.put(ped & (c.y < 55), STONE[3]); rg = ellipse_ring(c, x, 53, 13, 2.6, 0.5); c.put(rg, GOLD[0]); g.add(rg, LG['gold'], 0.7 + (0.8 if f in (land, land + 1) else 0))
    if f < go:
        u = f / float(go); sword(c, g, x - 1, 40 - 2 * u, -math.pi / 2, t, blade=28.0, s=0.95, fury=u)
    elif f < hit:                                                      # the old one goes, spinning
        u = (f - go + 1) / 5.0; sx, sy = lerp(x, fx, u), lerp(30, fy, u) - math.sin(u * math.pi) * 6; sword(c, g, sx - 6 * math.cos(u * 9), sy - 6 * math.sin(u * 9), u * 9 - math.pi / 2, t, blade=26.0, s=0.8, fury=1.0)
        for k in range(8):
            v = max(0.0, u - k * 0.05); m = c.disc(lerp(x, fx, v), lerp(30, fy, v) - math.sin(v * math.pi) * 6, 2.0); c.put(m, KW['crim4'], 0.5 - k * 0.05); g.add(m, LW['crimson'], 0.5 - k * 0.05)
    elif f < 16:
        sword(c, g, fx - 11, fy + 11, -math.pi / 4, t, blade=26.0, s=0.7, fury=1.0) if f < 14 else None
    z = lerp(-30, 24, min(1.0, max(0.0, (f - 6) / 5.0)) ** 1.8) + (2 if f == land + 1 else 0)
    if f >= 6:
        a = 1.0 if f < 20 else max(0.0, 1 - (f - 19) / 5.0); headsman(c, g, x, z, -math.pi / 2, hot=1.0 if f in (land, land + 1) else 0.0, s=0.95, back=28, a=a)
    if f >= 20:
        c2, g2 = blank(); sword(c2, g2, x - 1, 40, -math.pi / 2, t, blade=28.0, s=0.95); m = (c2.px[..., 3] > 0.5) & (c.B < (f - 19) / 5.0); c.px[m] = c2.px[m]; g.px[m, :3] += g2.px[m, :3]
    burst(c, g, f, hit, fx, fy, CRIM, LW['crimson'], 7441, arm=21, count=20, reach=20); burst(c, g, f, land, x, 50, GOLD, LG['gold'], 7442, arm=20, count=20, reach=22)
    if f == land:
        shake(c, g, 0, 1)
    finish(c, g, t, 7443, GOLD[0], KW['crim4'], LG['gold']); return c, g


def maestra_de_armas_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); x, y = 44.0, 32.0; q = f // 6; k = f % 6; gh = ((K['white'], CYA[1], BLUE[2]), LB)
    for r, col in ((29, GOLD[1]), (26, GOLD[2])):
        m = ellipse_ring(c, x, y, r, r * 0.93, 0.5); dash = ((np.arctan2(c.y - y, c.x - x) / (2 * math.pi) * 24 + t * 4) % 1) < 0.55; c.put(m & (dash | (r == 29)), col, 0.8); g.add(m, LG['gold'], 0.3)
    for i in range(4):                                                 # one quarter turn each loop would show; they go round once
        a = t * 2 * math.pi + i * math.pi / 2; on = i == (4 - q) % 4 and k in (1, 2, 3); out = 4.0 * (1 if on else 0); bx, by = x + math.cos(a) * (13 + out), y + math.sin(a) * (12 + out); hot = 1.0 if on else 0.0
        if i == 0:
            lance(c, g, bx, by, a, hot=hot, s=0.95, back=12)
        elif i == 1:
            headsman(c, g, bx + math.cos(a) * 5, by + math.sin(a) * 5, a, hot=hot, s=0.85, back=18)
        elif i == 2:
            flail(c, g, bx - math.cos(a) * 5, by - math.sin(a) * 5, a, bx + math.cos(a + 0.25) * 13, by + math.sin(a + 0.25) * 12, s=0.85, hot=hot, back=6)
        else:
            reaper(c, g, bx + math.cos(a) * 5, by + math.sin(a) * 5, a, hot=hot, s=0.72, back=20)
        if on:
            flash_star(c, g, f, q * 6 + 1, x + math.cos(a) * 29, y + math.sin(a) * 26, 12, CRIM, LW['crimson'], 1.4)
    shield(c, g, x, y + 1, W=8.2, H=21.0, flash=0.5 if k == 1 else 0.0, gem_gain=1.6)
    for i in range(4):
        burst(c, g, f, i * 6 + 1, x, y, GOLD, LG['gold'], 7451 + i, arm=6, count=8, reach=30, gravity=0.0)
    finish(c, g, t, 7455, GOLD[0], KW['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Martirio
def golpe_imprudente_frame(f):
    t = f / FRAMES; c, g = blank(); crimson_field(c, g, t); hit = 8; fx, fy = 58.0, 24.0; foe_sigil(c, g, fx, fy, t, r=11.0, hit=f - hit if f >= hit else -99); w = 0.0 if f < 4 else ((f - 3) / 5.0) ** 1.5 if f <= hit else 1.0 if f < 14 else 1 - ease_in_out((f - 13) / 11.0); ang = lerp(-2.45, 0.42, w) - (0.18 * f / 4.0 if f < 4 else 0); px, py = 22.0, 44.0
    if 4 <= f <= 10:                                                   # far too big a swing
        for k in range(22):
            b = ang - k * 0.09
            if b > -2.6:
                for r in (31, 36, 41, 46):
                    a = (1 - k / 22.0) * (1.0 if f <= hit else 0.6 - 0.2 * (f - hit)); m = c.disc(px + math.cos(b) * r, py + math.sin(b) * r, 2.7 - k * 0.08); c.put(m, KW['crim5'] if r == 41 else KW['crim3'], a); g.add(m, LW['crimson'], 0.6 * a)
    sword(c, g, px, py, ang, t, blade=34.0, s=1.1, fury=1.0 if 3 <= f <= 13 else 0.3); slash_line(c, g, fx, fy, 0.75, 26, 3.8 * (1 - (f - hit) / 6.0), BLOOD, LW['crimson'], 1 - (f - hit) / 7.0) if hit <= f <= hit + 5 else None; burst(c, g, f, hit, fx, fy, CRIM, LW['crimson'], 7461, arm=28, count=28, reach=28); discard_pile(c, g, 74, 58, 3); a = f - 10
    if 0 <= a and f < 23:                                              # and what it costs
        u = min(1.0, a / 6.0); wound(c, g, lerp(px, 74, u), lerp(py - 6, 50, u) - math.sin(u * math.pi) * 15, s=1.05, ang=(1 - u) * 4.0, lit=1.0 if a < 9 else 0.4); burst(c, g, f, 16, 74, 50, CRIM, LW['crimson'], 7462, arm=13, count=12, reach=12)
    if f in (hit, hit + 1):
        shake(c, g, 2 if f == hit else -1, 1)
    finish(c, g, t, 7463, KW['crim4'], GOLD[1], LW['crimson']); return c, g


def tragarse_el_dolor_frame(f):
    t = f / FRAMES; c, g = blank(); red_chapel(c, g, t); x, y = 44.0, 38.0; hits = (6, 11)
    c2, g2 = blank()
    for i, h in enumerate(hits):
        a = f - h + 7
        if 0 <= a < 7:
            u = a / 7.0; s = -1 if i == 0 else 1; wound(c, g, lerp(x + s * 34, x, ease_in_out(u)), lerp(10, y - 1, u ** 2) - math.sin(u * math.pi) * 5, s=1.35 - 0.55 * u, ang=s * (0.5 + u * 1.2), lit=0.9)
    cup = np.zeros((AH, AW), bool); dx, dy = c.x - x, c.y - y; bowl = (dy >= 0) & (dy <= 12) & (np.abs(dx) <= 13.5 - (dy / 12.0) ** 2 * 9.0); rim = np.hypot(dx / 13.5, dy / 3.0) <= 1; stem = (np.abs(dx) <= 1.8) & (dy > 11) & (dy <= 18); foot = (np.hypot(dx / 9.0, (dy - 19) / 2.6) <= 1); m = bowl | rim | stem | foot; c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); c.put(m & (dx < -3), GOLD[0]); c.put(m & (dx > 7), GOLD[2]); c.put(bowl & (np.abs(dy - 5) < 0.8), KW['crim3']); gm = np.abs(dx) + np.abs(dy - 5) <= 3; c.put(gm, KW['crim4']); c.put(np.abs(dx) + np.abs(dy - 5) <= 1, KW['crim5']); g.add(gm, LW['crimson'], 1.0); inn = np.hypot(dx / 11.5, dy / 2.0) <= 1; c.put(inn, KW['crim2']); c.put(inn & (dy < 0), KW['crim1']); rip = inn & (((np.hypot(dx / 11.5, dy / 2.0) * 3 - t * 6) % 1) < 0.3); c.put(rip, KW['crim4']); g.add(inn, LW['crimson'], 0.5)
    for i, h in enumerate(hits):
        burst(c, g, f, h, x, y - 2, CRIM, LW['crimson'], 7471 + i, arm=14, count=14, reach=15); splash(c, g, f, h, x, y - 2, seed=7473 + i)
    a = f - 13
    if a >= 0:                                                         # it gives her this
        u = ease_out(min(1.0, a / 5.0)); al = f < 23; (mana_drop(c, g, x, lerp(y, 17, u), 1.2 + 1.6 * u, 1.5) if al else None)
        for k in range(8):
            an = k * math.pi / 4 + t * math.pi; l = c.line(x + math.cos(an) * 14, 17 + math.sin(an) * 14, x + math.cos(an) * 18, 17 + math.sin(an) * 18); c.put(l, BLUE[0], u * 0.9 if al else 0.2); g.add(l, LB, u * 0.8 if al else 0.2)
    burst(c, g, f, 17, x, 17, BLUE, LB, 7475, arm=18, count=16, reach=18); finish(c, g, t, 7476, KW['crim4'], BLUE[0], LW['crimson']); return c, g


def costuras_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); x, y = 30.0, 32.0; k = min(1.0, max(0.0, (f - 1) / 10.0)) if f < 21 else 0.0; done = 12 <= f < 21
    if not done:
        wound(c, g, x, y, s=3.4, lit=0.9 * (1 - k), sewn=k)
    else:
        a = f - 12; shield(c, g, x, y, W=13.5, H=37.0, flash=max(0.0, 1 - a / 4.0)); ward_n(c, g, x, y, 20 + min(4, a), a=max(0.0, 1 - a / 9.0))
    if f < 12:                                                         # the needle, in and out along the cut
        co, si = 0.5 / 0.8766, 0.72 / 0.8766; p = (-5 + 10.5 * k) * 3.4 / 0.8766; s = math.sin(f * math.pi); side = 9 * (1 if f % 2 else -1); nx, ny = x - co * p * 1.0 + 0, y + si * p; nx, ny = x - 0.57 * p + side * 0.82, y + 0.82 * p + side * 0.57; an = math.atan2(-side * 0.57, -side * 0.82); u, v = axes(c, nx, ny, an); m = (np.abs(v) <= 0.9 * np.clip((7 - u) / 5.0, 0, 1) + 0.25) & (u >= -7) & (u <= 7); c.put(outline_mask(m), K['ink']); c.put(m, SILVER[0]); c.put((np.abs(u + 5) < 1) & (np.abs(v) < 0.5), K['ink'])
        ex, ey = nx - math.cos(an) * 6, ny - math.sin(an) * 6
        for j in range(24):
            w = j / 23.0; qx, qy = lerp(ex, 84, w), lerp(ey, 8, w) + math.sin(w * math.pi) * (9 + 3 * math.sin(t * 4 * math.pi)); m = c.disc(qx, qy, 0.8); c.put(m, GOLD[0]); g.add(m, LG['gold'], 0.6)
    burst(c, g, f, 12, x, y, BLUE, LB, 7481, arm=26, count=26, reach=28); a = f - 14
    if 0 <= a and f < 23:
        u = ease_out(min(1.0, a / 5.0)); type_card(c, g, lerp(x, 69, u), 32 - math.sin(u * math.pi) * 12, 'skill', wscale=max(0.2, abs(math.cos(a * 0.75))) if a < 5 else 1.0, size=0.8 + 1.0 * u, glow=0.7)
    burst(c, g, f, 19, 69, 32, GOLD, LG['gold'], 7482, arm=15, count=12, reach=15); finish(c, g, t, 7483, GOLD[0], BLUE[0], LG['gold']); return c, g


def orgullo_de_cicatrices_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); x, y = 44.0, 33.0; hits = (3, 9, 15); n = sum(f >= h for h in hits) if f < 22 else 0; age = last_hit(f, hits)
    ch = c.poly([(x - 16, y - 17), (x - 6, y - 19), (x - 4, y - 15), (x + 4, y - 15), (x + 6, y - 19), (x + 16, y - 17), (x + 17, y - 6), (x + 13, y + 12), (x, y + 17), (x - 13, y + 12), (x - 17, y - 6)]); tab = c.poly([(x - 11, y + 13), (x + 11, y + 13), (x + 9, y + 28), (x, y + 25), (x - 9, y + 28)])
    c.put(outline_mask(tab), K['ink']); c.put(tab, KW['crim2']); c.put(tab & (c.x < x), KW['crim3']); c.put(outline_mask(ch), K['ink']); c.put(ch, SILVER[2]); c.put(ch & (c.x < x + 1), hexc('#a3aecb')); c.put(ch & (c.x + c.y * 0.5 < x + y * 0.5 - 9), SILVER[1]); c.put(ch & (np.abs(c.x - x) < 0.7), K['ink'], 0.6); c.put(ch & ~erode(ch), GOLD[1]); c.put(ch & (np.abs(c.y - y - 9 + ((c.x - x) / 9.0) ** 2) < 0.7), hexc('#4d5877'))
    for s in (-1, 1):
        p = (((c.x - x - s * 19) / 8.0) ** 2 + ((c.y - y + 14) / 6.0) ** 2) <= 1; c.put(outline_mask(p), K['ink']); c.put(p, SILVER[1 if s < 0 else 2]); c.put(p & ~erode(p) & (c.y > y - 14), GOLD[1]); c.put(p & (np.abs(c.y - y + 12) < 0.6), hexc('#4d5877'))
    for i, (x0, y0, x1, y1) in enumerate(((-11, -11, 4, 2), (12, -9, 0, 7), (-9, 2, 7, 11))):
        l = c.line(x + x0, y + y0, x + x1, y + y1); d = dilate(l) & ch; hot = 1.0 if f == hits[i] else 0.0
        if i < n:
            c.put(d, KW['crim1']); c.put(l & ch, KW['crim5'] if (f - hits[i]) < 4 else KW['crim4']); g.add(d, LW['crimson'], 0.9 if f - hits[i] < 5 else 0.5)
            for j in range(4):
                w = (j + 0.5) / 4; px, py = x + lerp(x0, x1, w), y + lerp(y0, y1, w); nx, ny = -(y1 - y0), (x1 - x0); nn = math.hypot(nx, ny); s = c.line(px - nx / nn * 2, py - ny / nn * 2, px + nx / nn * 2, py + ny / nn * 2); c.put(s & ch, KW['crim2'])
        a = f - hits[i] + 3
        if 0 <= a < 3:                                                 # another one from the deck
            u = (a + 1) / 3.0; s = -1 if i != 1 else 1; wound(c, g, lerp(x + s * 42, x + (x0 + x1) / 2, u), lerp(8, y, u), s=1.3 - 0.4 * u, ang=s * u, lit=1.0)
        burst(c, g, f, hits[i], x + (x0 + x1) / 2, y + (y0 + y1) / 2, CRIM, LW['crimson'], 7491 + i, arm=16, count=14, reach=16)
    for i in range(3):                                                 # Fuerza
        a = f - hits[i] - 1
        if a >= 0 and f < 22:
            for s in (-1, 1):
                yy = 50 - i * 10 + max(0, 3 - a); m = chevron(c, x + s * 34, yy); m = m if m is not None else None
                v = (np.abs(c.y - yy - np.abs(c.x - x - s * 34) * 0.8) <= 1.5) & (np.abs(c.x - x - s * 34) <= 5); c.put(outline_mask(v), K['ink']); c.put(v, KW['crim4']); c.put(v & (c.y < yy + np.abs(c.x - x - s * 34) * 0.8), KW['crim5']); g.add(v, LW['crimson'], 1.0 if a < 3 else 0.5)
    finish(c, g, t, 7495, KW['crim4'], GOLD[0], LW['crimson']); return c, g


def dolor_util_frame(f):
    t = f / FRAMES; c, g = blank(); blood_altar(c, g, t); foes = ((72, 13), (76, 33), (66, 50)); order = (1, 0, 2); x0 = 20.0
    for i, (sx, sy) in enumerate(foes):
        k = order.index(i); h = 6 + k * 8; a = (f - h) % FRAMES; foe_sigil(c, g, sx, sy, t + i * 0.2, r=7.5, hit=a if a < 6 else -99)
    for k in range(3):
        b = k * 8; a = (f - b) % FRAMES; tx, ty = foes[order[k]]
        yy = 32.0
        if a >= 20:                                                    # the next one comes up from the hand
            u = ease_out((a - 19) / 5.0); wound(c, g, x0, lerp(66, yy, u), s=1.9, lit=0.7)
        elif a < 2:
            wound(c, g, x0, yy, s=1.9 + 0.2 * a, lit=1.5)
        elif a < 6:                                                    # it folds into a dart
            u = (a - 1) / 5.0; px, py = lerp(x0, tx, u), lerp(yy, ty, u); an = math.atan2(ty - yy, tx - x0); uu, vv = axes(c, px, py, an); m = (uu >= -9) & (uu <= 9) & (np.abs(vv) <= np.where(uu > 0, 4.0 * (9 - uu) / 9.0, 4.0 - 2.4 * np.abs(uu + 4) / 5.0 * (uu < -4))); c.put(outline_mask(m), K['ink']); c.put(m, KW['crim2']); c.put(m & (vv < 0), KW['crim4']); c.put(m & (np.abs(vv) < 0.7), KW['crim5']); g.add(m, LW['crimson'], 1.0); beam(c, g, lerp(x0, px, 0.35), lerp(yy, py, 0.35), px, py, (KW['crim5'], KW['crim3'], KW['crim1']), LW['crimson'], 0.7)
        burst(c, g, f, (b + 6) % FRAMES, tx, ty, CRIM, LW['crimson'], 7501 + k, arm=18, count=18, reach=17); burst(c, g, f, (b + 1) % FRAMES, x0, yy, CRIM, LW['crimson'], 7504 + k, arm=14, count=10, reach=15)
    finish(c, g, t, 7508, KW['crim4'], K['violet3'], LW['crimson']); return c, g


def el_martirio_frame(f):
    t = f / FRAMES; c, g = blank(); ruined_cathedral(c, g, t); x, y = 44.0, 31.0; go = 12; foes = ((9, 13), (79, 13), (10, 53), (78, 53)); dirs = [(-1, -0.72), (1, -0.72), (-1, 0.66), (1, 0.66), (-0.25, -1), (0.3, -1)]
    for i, (sx, sy) in enumerate(foes):
        foe_sigil(c, g, sx, sy, t + i * 0.13, r=6.5, hit=f - go - 3 if f >= go + 3 else -99)
    out = 0.0 if f < go else ease_out((f - go + 1) / 4.0); n = min(6, f // 2 + 1) if f < go else 6
    beat = 1.0 if f in (go - 1, go) else 0.4 + 0.4 * math.sin(t * 8 * math.pi); life_heart(c, g, x, y, s=2.0, fill=1.0 if f < go else max(0.35, 1 - (f - go) * 0.12) if f < 20 else 0.4 + 0.15 * (f - 19), crack=0.0 if f < 2 else 1.0 if f < 20 else 0.0, flash=1.0 if f == go else 0.0, beat=beat)
    for i, (dx, dy) in enumerate(dirs):                                # each wound is a blade she kept
        nn = math.hypot(dx, dy); dx, dy = dx / nn, dy / nn; born = i * 2; a = f - born
        if f < go and a >= 0:
            d = lerp(40, 13, min(1.0, (a + 1) / 2.0)); an = math.atan2(-dy, -dx)
        elif f >= go and out < 1.0 and f < 17:
            d = 13 + out * 38; an = math.atan2(dy, dx)
        else:
            continue
        px, py = x + dx * d, y + dy * d; u, v = axes(c, px, py, an); m = (u >= -8) & (u <= 11) & (np.abs(v) <= 1.7 * np.clip((11 - u) / 5.0, 0, 1) + 0.2); gd = (np.abs(u + 8) <= 0.9) & (np.abs(v) <= 3.6); hd = (u >= -13) & (u < -8) & (np.abs(v) <= 0.9); metal(c, g, m, v, 1.0 if f >= go else 0.3); c.put(outline_mask(gd | hd) & ~m, K['ink']); c.put(gd, GOLD[0]); c.put(hd, KW['crim2'])
        burst(c, g, f, born + 1, x + dx * 6, y + dy * 6, CRIM, LW['crimson'], 7511 + i, arm=8, count=6, reach=8)
    for i, (sx, sy) in enumerate(foes):
        burst(c, g, f, go + 3, sx, sy, CRIM, LW['crimson'], 7521 + i, arm=15, count=14, reach=14)
    burst(c, g, f, go, x, y, (K['white'], KW['crim5'], KW['crim3']), LW['crimson'], 7525, arm=36, count=34, reach=40, gravity=0.0); ring(c, g, x, y, 10 + (f - go) * 6, KW['crim5'], LW['crimson'], max(0.0, 1 - (f - go) / 6.0), 1.2) if f >= go else None
    if f in (go, go + 1):
        shake(c, g, 1 if f == go else -1, 1)
    finish(c, g, t, 7526, KW['crim4'], GOLD[0], LW['crimson']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v)}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
