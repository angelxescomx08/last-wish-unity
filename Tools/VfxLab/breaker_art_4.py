"""Animated pixel-art illustrations for the second lot of cards made to break the game (Domain BreakerContent; 88x64, 24 frames at 12 fps, seamless loop), fourth part:
luck that decides everything and a body that never stops growing.
  dama_de_la_suerte     Dama de la Suerte (Críticos: el doble): the queen of a deck, a clover in her hand; the wheel behind her stops on the star and a cut lands twice.
  tentar_a_la_suerte    Tentar a la Suerte (+10 de Suerte): three fingers of light rub a clover and a fourth leaf opens.
  ruleta_del_verdugo    Ruleta del Verdugo (5 de 6: Multi ×3; la otra, media vida): a revolver's drum spins; five chambers hold an × and one a skull.
  amano                 Amaño (la próxima moneda, tirada o Crítico sale a tu favor): under the table a loaded die is turned with a thread until the six is up.
  todo_o_nada           Todo o Nada (×4 si mata): every coin is pushed to one card; it turns over.
  comer_bien            Comer Bien (cura; vida máxima si está llena): a steaming plate; the heart eats, fills and grows a size.
  aplastar              Aplastar (la cuarta parte de tu vida máxima): a heart the size of a boulder falls on a sigil.
  banquete              Banquete (si mata, +4 de vida máxima para siempre): a cleaver falls, and the table behind it fills.
  corazon_gigante       Corazón Gigante (vida y vida máxima, el doble): the heart beats, and at each beat it no longer fits in the picture.
  latido_del_titan      Latido del Titán (Fuerza por tu vida máxima): a giant's heart in the rock; each beat sends chevrons up its veins.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, flame
from warrior_art import shake, rising_chevrons, dust_puffs
from rogue_pool_art_3 import slash_line, card_table
from rogue_pool_art_4 import gambling_den, die_landed, nebula
from rogue_pool_art_5 import fortune_temple, ballroom, war_table
from warrior_pool_art import foe_sigil, life_heart, heal_crosses, heart_mask, KW, LW
from warrior_pool_art_2 import arena_night, dungeon_wall, forge_night
from warrior_pool_art_3 import quarry, red_chapel
from mage_pool_art import KG, LG, lerp, smoke, arcane_hall, drip_cave
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB, CRIM_PAL, GOLD_PAL
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from combo_art_3 import face_coin, suit_card
from strategy_art_5 import card
from breaker_art import HOT, box, times, number, multi, pop_of, grow, night
from breaker_art_2 import gold_star, star5

LEAFG = (hexc('#d8ffb0'), hexc('#6cd860'), hexc('#2a8a3e'), hexc('#0f3a20')); LGR = np.array([0.4, 1.0, 0.4, 1])


def clover(c, g, x, y, r, leaves=4, last=1.0, ang=0.0, lit=0.5, stem=True):
    """A clover of heart-shaped leaves; the last one opens with `last` 0..1."""
    m = np.zeros((AH, AW), bool); hl = np.zeros((AH, AW), bool); vn = np.zeros((AH, AW), bool)
    if stem:
        for k in range(12):
            m |= c.disc(x + 2.4 * math.sin(k * 0.24), y + k * r * 0.13, 0.9)
    for i in range(leaves):
        s = r * (last if i == leaves - 1 else 1.0)
        if s < 0.6:
            continue
        an = -math.pi / 4 + i * math.pi / 2 + ang if leaves == 4 else -math.pi / 2 + i * 2 * math.pi / 3 + ang; ux, uy = math.cos(an), math.sin(an); vx, vy = -uy, ux
        for sg in (-1, 1):
            m |= c.disc(x + ux * s * 0.66 + vx * sg * s * 0.30, y + uy * s * 0.66 + vy * sg * s * 0.30, s * 0.36)
        m |= c.poly([(x, y), (x + ux * s * 0.7 + vx * s * 0.62, y + uy * s * 0.7 + vy * s * 0.62), (x + ux * s * 0.7 - vx * s * 0.62, y + uy * s * 0.7 - vy * s * 0.62)]); vn |= c.line(x + ux * s * 0.2, y + uy * s * 0.2, x + ux * s * 0.7, y + uy * s * 0.7)
    c.put(outline_mask(m), K['ink']); c.put(m, LEAFG[1]); c.put(m & ~shift(m, -1, -1), LEAFG[2]); c.put(m & ~shift(m, 1, 1), LEAFG[0]); c.put(vn, LEAFG[2]); g.add(m, LGR, 0.35 * lit)


# ---------------------------------------------------------------------------------------- Dama de la Suerte
def dama_de_la_suerte_frame(f):
    t = f / FRAMES; c, g = blank(); fortune_temple(c, g, t); hit = 11; wx, wy = 25.0, 31.0; sp = f / float(hit) if f < hit else 1.0; an = (1 - (1 - sp) ** 2.2) * 2 * math.pi * 1.0; n = 8; r = np.hypot(c.x - wx, c.y - wy); th = np.arctan2(c.y - wy, c.x - wx) + math.pi / 2 - an; sl = np.floor(((th / (2 * math.pi)) % 1) * n + 0.5) % n; w = r <= 21; c.put(outline_mask(w), K['ink']); c.put(w, GOLD[1]); i = r <= 18.5
    for k in range(n):
        c.put(i & (sl == k), (HOT[1] if k == 0 else (hexc('#4a1a6a') if k % 2 else hexc('#7a1a2c')))); q = -math.pi / 2 + an + k * 2 * math.pi / n; px, py = wx + math.cos(q) * 13, wy + math.sin(q) * 13
        if k == 0:
            gold_star(c, g, px, py, 4.2)
        else:
            c.put(c.disc(px, py, 1.5), (hexc('#c79bff') if k % 2 else hexc('#ff8a7a')))
        c.put(c.disc(wx + math.cos(q + math.pi / n) * 19.8, wy + math.sin(q + math.pi / n) * 19.8, 0.9), K['white'])
    c.put(c.disc(wx, wy, 4), K['ink']); c.put(c.disc(wx, wy, 3), GOLD[0]); pt = c.poly([(wx - 4, wy - 25), (wx + 4, wy - 25), (wx, wy - 16)]); c.put(outline_mask(pt), K['ink']); c.put(pt, KG['crim4'])
    x, y = 66.0, 31.0; m = (np.abs(c.x - x) <= 16) & (np.abs(c.y - y) <= 25) & ~((np.abs(c.x - x) > 14.5) & (np.abs(c.y - y) > 23.5)); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#f8f0dc')); c.put(m & ~erode(m), GOLD[1]); hx, hy = x, y - 7
    hr = c.disc(hx, hy + 1, 8) | box(c, hx - 8, hy + 1, hx + 8, hy + 12); c.put(hr & m, hexc('#7a2a2c')); dr = c.poly([(hx - 5, hy + 10), (hx + 5, hy + 10), (hx + 14, y + 23), (hx - 14, y + 23)]); c.put(dr & m, hexc('#1f7a4a')); c.put(dr & m & (np.abs(c.x - x) < 3), hexc('#6cd860')); c.put(dr & (np.abs(c.y - (hy + 13)) < 1), GOLD[0]); fc = c.disc(hx, hy + 2, 5.4); c.put(fc, hexc('#f0cfae')); e = 1 if f % 12 != 10 else 0
    for sg in (-1, 1):
        c.put(box(c, hx + sg * 2 - 0.4, hy + 1, hx + sg * 2 + 0.4, hy + 1 + e), K['ink'])
    c.put(box(c, hx - 1, hy + 5, hx + 1, hy + 5), KG['crim3']); cr = c.poly([(hx - 7, hy - 4), (hx - 8, hy - 12), (hx - 3.5, hy - 8), (hx, hy - 13), (hx + 3.5, hy - 8), (hx + 8, hy - 12), (hx + 7, hy - 4)]); c.put(outline_mask(cr) & m, GOLD[2]); c.put(cr, HOT[1]); c.put(cr & (c.x < hx), HOT[0]); clover(c, g, x + 8, y + 10, 5.6, 4, 1.0, 0.0, 0.9 + pop_of(f, hit)); won = hit <= f < 23
    if won:
        a = f - hit; ring(c, g, x + 8, y + 10, 8 + (a % 6) * 1.6, LEAFG[0], LGR, 1 - (a % 6) / 6.0)
        for k, b in enumerate((hit + 2, hit + 5)):
            q = f - b
            if 0 <= q <= 5:
                slash_line(c, g, 44, 32, -0.7 if k == 0 else 0.7, 36, 4.0 * (1 - q / 6.0), GOLD_PAL, LG['gold'], 1 - q / 7.0)
    burst(c, g, f, hit, wx, wy - 13, HOT, LG['gold'], 9601, arm=16, count=16, reach=16); finish(c, g, t, 9602, LEAFG[0], GOLD[0], LGR); return c, g


# ---------------------------------------------------------------------------------------- Tentar a la Suerte
def tentar_a_la_suerte_frame(f):
    t = f / FRAMES; c, g = blank(); nebula(c, g, t); hit = 11; a = f - hit; x, y = 44.0, 27.0; last = 0.0 if a < 0 else min(1.15, grow(a + 1, 4)) if f < 21 else (24 - f) / 4.0; rub = math.sin(f * 1.4) * 4 if f < hit else 0.0
    hr = 24 + 1.2 * math.sin(t * 4 * math.pi)
    for k in range(12):
        q = k * math.pi / 6 + t * math.pi / 3; l = c.line(x + math.cos(q) * (hr - 2), y + math.sin(q) * (hr - 2), x + math.cos(q) * (hr + 5 + 4 * max(0.0, last)), y + math.sin(q) * (hr + 5 + 4 * max(0.0, last))); c.put(l, LEAFG[1], 0.3 + 0.7 * min(1.0, last)); g.add(l, LGR, 0.2 + 0.8 * min(1.0, last))
    clover(c, g, x, y, 21, 4, last, 0.05 * math.sin(t * 2 * math.pi), 0.5 + 0.8 * pop_of(f, hit))
    if f < hit + 2:                                                    # fingers of light that rub it
        al = 1.0 if f < hit else 0.4
        for k in range(3):
            fx, fy = 58 + k * 7.5 + rub, 41 + k * 1.5; m = np.zeros((AH, AW), bool)
            for q in range(14):
                m |= c.disc(fx + q * 1.1, fy + q * 1.7, 2.7 + q * 0.05)
            c.put(dilate(m) & ~m, hexc('#8a5a1e'), al); c.put(m, HOT[1], al); c.put(m & ~shift(m, 2, 0), HOT[0], al); g.add(m, LG['gold'], 0.3 * al)
        sparks(c, g, f, f - f % 3, 57 + rub, 40, 9610 + f // 3, 6, (0.5, 1.6), 4, LEAFG, LGR, gravity=0.0)
    if a >= 1 and f < 23:
        number(c, g, '+10', 15, 53, 2, 0.6 + pop_of(f, hit + 1), (LEAFG[0], LEAFG[1], LEAFG[2], LEAFG[3]))
    burst(c, g, f, hit, x - 9, y - 9, LEAFG, LGR, 9619, arm=22, count=24, reach=28); finish(c, g, t, 9620, LEAFG[0], GOLD[0], LGR); return c, g


# ---------------------------------------------------------------------------------------- Ruleta del Verdugo
def little_skull(c, g, x, y, s=1.0, lit=0.6, a=1.0):
    m = c.disc(x, y - 0.8 * s, 3.7 * s) | box(c, x - 1.9 * s, y + 1.5 * s, x + 1.9 * s, y + 4 * s); c.put(outline_mask(m), K['ink'], a); c.put(m, hexc('#f0e6d6'), a); c.put(m & (c.x > x + 1), hexc('#b8a894'), a)
    for sg in (-1, 1):
        e = c.disc(x + sg * 1.6 * s, y - 0.5 * s, 0.95 * s); c.put(e, KG['crim3'], a); g.add(e, LW['crimson'], 1.6 * lit * a)
    c.put(box(c, x, y + 2.4 * s, x, y + 4 * s), K['ink'], a)


def ruleta_del_verdugo_frame(f):
    t = f / FRAMES; c, g = blank(); gambling_den(c, g, t); x, y = 38.0, 32.0; hit = 13; sp = min(1.0, f / float(hit)); an = (1 - (1 - sp) ** 2.4) * 2 * math.pi; a = f - hit; k = 1 + 0.05 * pop_of(f, hit); r = np.hypot(c.x - x, c.y - y)
    m = r <= 27 * k
    for i in range(6):                                                 # the flutes of the drum
        q = -math.pi / 2 + an + (i + 0.5) * math.pi / 3; m &= np.hypot(c.x - x - math.cos(q) * 30 * k, c.y - y - math.sin(q) * 30 * k) > 6.2
    c.put(outline_mask(m), K['ink']); c.put(m, K['steel1']); c.put(m & (c.x + c.y < x + y - 10), K['steel2']); c.put(m & (r > 24.5) & (c.x + c.y < x + y), K['steel4']); c.put(m & (c.x + c.y > x + y + 16), K['steel0']); hu = r <= 4.2; c.put(hu, K['ink']); c.put(r <= 3, GOLD[1])
    for i in range(6):
        q = -math.pi / 2 + an + i * math.pi / 3; px, py = x + math.cos(q) * 16, y + math.sin(q) * 16; h = c.disc(px, py, 6.9); c.put(h, K['ink']); c.put(c.disc(px, py, 5.8), hexc('#1a1428')); top = i == 0
        if i == 3:
            little_skull(c, g, px, py, 1.05, 0.8 + 0.4 * math.sin(t * 6 * math.pi))
        else:
            times(c, g, px, py, 0.62 + (0.25 * pop_of(f, hit) if top else 0), 0.6 + (0.8 if top and a >= 0 and f < 22 else 0))
    pt = c.poly([(x - 4, 0), (x + 4, 0), (x, 6)]); c.put(outline_mask(pt), K['ink']); c.put(pt, HOT[1]); g.add(pt, LG['gold'], 0.6)
    if a >= 0 and f < 23:
        for j in range(3):
            if a >= 1 + j:
                times(c, g, 76, 50 - j * 18, 0.95 + 0.3 * pop_of(f, hit + 1 + j, 4), 0.8)
            burst(c, g, f, hit + 1 + j, 76, 50 - j * 18, HOT, LG['gold'], 9631 + j, arm=9, count=8, reach=10)
    burst(c, g, f, hit, x, y - 16, HOT, LG['gold'], 9635, arm=18, count=14, reach=20); finish(c, g, t, 9636, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Amaño
def big_dice(c, g, x, y, s, n, ang=0.0, lit=0.0):
    """A die seen flat on: s = half its side; its face shows n."""
    co, si = math.cos(ang), math.sin(ang); lx, ly = (c.x - x) * co + (c.y - y) * si, -(c.x - x) * si + (c.y - y) * co; m = (np.abs(lx) <= s) & (np.abs(ly) <= s) & ~((np.abs(lx) > s - 1.4) & (np.abs(ly) > s - 1.4)); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#f4ecd8')); c.put(m & (lx + ly < -s * 0.9), K['white']); c.put(m & ((lx > s - 1.6) | (ly > s - 1.6)), hexc('#b8a68a')); d = s * 0.55; P = {1: ((0, 0),), 2: ((-d, -d), (d, d)), 3: ((-d, -d), (0, 0), (d, d)), 4: ((-d, -d), (d, -d), (-d, d), (d, d)), 5: ((-d, -d), (d, -d), (0, 0), (-d, d), (d, d)), 6: ((-d, -d), (d, -d), (-d, 0), (d, 0), (-d, d), (d, d))}[n]
    for px, py in P:
        q = np.hypot(lx - px, ly - py) <= s * 0.19; c.put(q, KG['crim3']); g.add(q, LW['crimson'], lit)


def amano_frame(f):
    t = f / FRAMES; c, g = blank(); card_table(c, g, t); hit = 11; a = f - hit; x = 44.0; tb = box(c, 0, 40, AW, 46); c.put(tb, hexc('#5a3420')); c.put(box(c, 0, 40, AW, 41), hexc('#a86a3c')); un = box(c, 0, 46, AW, 63); c.put(un, hexc('#120a14')); c.put(un & (((c.x + c.y) % 7) < 1), hexc('#1e1220')); u = 0.0 if f < 4 else min(1.0, (f - 4) / 7.0) if f < 20 else 1 - (f - 20) / 4.0; an = ease_in_out(u) * math.pi / 2; y = 27 - 5 * math.sin(u * math.pi); big_dice(c, g, x, y, 11.5, 1 if u < 0.5 else 6, an if u < 0.5 else an - math.pi / 2, 0.3 + 1.0 * pop_of(f, hit))
    mg = (np.abs(np.hypot(c.x - 44, (c.y - 53)) - 6.5) <= 2.2) & (c.y >= 52) | box(c, 36, 48, 39, 53) | box(c, 49, 48, 52, 53); c.put(outline_mask(mg), K['ink']); c.put(mg, KG['crim3']); c.put(mg & (c.x < 44), KG['crim4']); c.put(mg & (c.y < 50), K['steel4']); on = 3 <= f < 20
    if on:                                                             # the magnet under the table does it
        for k in range(3):
            q = ((t * 4 + k / 3.0) % 1); m = np.abs(np.hypot((c.x - 44) * 0.8, c.y - 48) - 4 - q * 15) <= 0.7; m &= (c.y < 48) & (np.abs(c.x - 44) < 6 + q * 12); c.put(m, VIO[1], 1 - q); g.add(m, L['violet'], 1.0 * (1 - q))
    hd = c.poly([(56, 63), (54, 57), (50, 54), (50, 50), (54, 51), (60, 54), (68, 63)]); c.put(outline_mask(hd), K['ink']); c.put(hd, hexc('#4a2a66')); c.put(hd & ~shift(hd, 1, 1), hexc('#8a5ab8'))
    if hit <= f < 22:
        gold_star(c, g, 16, 20, 5.5 + 3 * pop_of(f, hit)); gold_star(c, g, 72, 20, 5.5 + 3 * pop_of(f, hit + 1)) if a >= 1 else None
    burst(c, g, f, hit, x, y, HOT, LG['gold'], 9641, arm=20, count=18, reach=22); finish(c, g, t, 9642, VIO[0], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Todo o Nada
def todo_o_nada_frame(f):
    t = f / FRAMES; c, g = blank(); war_table(c, g, t); fe = c.y >= 0; c.put(fe & (((c.x + c.y) % 2) < 1), hexc('#123a2a'), 0.8); hit = 11; a = f - hit; u = 0.0 if f < 3 else ease_in_out(min(1.0, (f - 3) / 6.0)) if f < 21 else 1 - (f - 21) / 3.0; cx, cy = 62.0, 30.0
    ci = np.abs(np.hypot((c.x - cx) / 1.0, (c.y - cy) / 1.25) - 20) <= 0.8; c.put(ci, hexc('#6cd8a0'), 0.8); w = 1.0
    if hit - 2 <= f <= hit + 1:
        w = abs(math.cos((f - hit + 2) / 3.0 * math.pi)); w = max(0.1, w)
    face = a >= 0 and f < 22
    if face:
        s = 2.15 + 0.35 * pop_of(f, hit); card(c, g, cx, cy, 'attack', s, w=w, frame=HOT[1], lit=0.8, f=f)
    else:
        m = (np.abs(c.x - cx) <= 6 * 2.1 * w) & (np.abs(c.y - cy) <= 8.6 * 2.1); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); i = erode(erode(m)); c.put(i, hexc('#3a1a5c')); c.put(i & (((np.abs(c.x - cx) + np.abs(c.y - cy)) % 6) < 1.4), VIO[1]); q = (np.abs(c.x - cx) / max(0.2, w) + np.abs(c.y - cy)) <= 5; c.put(q, GOLD[0]); g.add(q, LG['gold'], 0.4)
    hs = (6, 9, 5, 8, 4)
    for k, h in enumerate(hs):                                         # everything she has slides to it
        bx = lerp(7 + (k % 3) * 11, 34 + (k % 3) * 5, u); by = lerp(56 - (k // 3) * 15, 58 - (k // 3) * 9, u)
        for j in range(h):
            y = by - j * 2.0; m = (np.hypot((c.x - bx) / 5.4, (c.y - y) / 2.3) <= 1); c.put(outline_mask(m), K['ink']); c.put(m, (GOLD[1], KG['crim3'], CYA[1])[k % 3] if j % 2 == 0 else hexc('#f4ecd8')); c.put(m & (c.y < y - 0.8), HOT[0] if j == h - 1 else GOLD[0], 0.8)
    if face and a >= 2:
        number(c, g, 'x4', 20, 14, 3, 0.6 + pop_of(f, hit + 2)); burst(c, g, f, hit + 2, 20, 14, HOT, LG['gold'], 9651, arm=12, count=14, reach=16)
    burst(c, g, f, hit, cx, cy, HOT, LG['gold'], 9652, arm=28, count=28, reach=30); finish(c, g, t, 9653, GOLD[0], hexc('#6cd8a0'), LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Comer Bien
def comer_bien_frame(f):
    t = f / FRAMES; c, g = blank(); night(c, g, t, '#1a0e10', '#2e1a16', '#4a2a1e', '#5a3420', 46); bites = (3, 7, 11); n = sum(f >= b for b in bites) if f < 22 else 0; px, py = 25.0, 45.0
    pl = np.hypot((c.x - px) / 20.0, (c.y - py - 4) / 5.0) <= 1; c.put(outline_mask(pl), K['ink']); c.put(pl, hexc('#e8e4f0')); c.put(pl & (c.y > py + 5), hexc('#a8a0b8')); c.put(np.hypot((c.x - px) / 15.0, (c.y - py - 3) / 3.2) <= 1, hexc('#c8c0d8'))
    ro = (np.hypot((c.x - px + 2) / 12.5, (c.y - py + 3) / 8.5) <= 1) & (c.y < py + 3); bo = box(c, px + 9, py - 6, px + 19, py - 4) | c.disc(px + 19, py - 7, 2.2) | c.disc(px + 20, py - 3.6, 2.2)
    for k in range(n):                                                 # bite by bite
        ro &= np.hypot(c.x - (px - 13 + k * 8.0), c.y - (py - 8 + k * 0.6)) > 6.6
    m = ro | bo; c.put(outline_mask(m), K['ink']); c.put(bo, hexc('#f8f0dc')); c.put(ro, hexc('#a85a24')); c.put(ro & (c.x + c.y * 1.5 < px + py * 1.5 - 8), hexc('#e09a4a')); c.put(ro & (((c.x * 2 + c.y) % 9) < 1), hexc('#6a3010')); g.add(ro, LG['gold'], 0.15)
    for k in range(3):
        x0 = px - 8 + k * 8; s = np.abs(c.x - (x0 + 1.8 * np.sin(c.y * 0.42 + t * 4 * math.pi + k))) <= 0.7; s &= (c.y > 13 + k * 2) & (c.y < 33); c.put(s & (((c.y + f) % 4) < 3), hexc('#f8e8d8'), 0.5)
    fl = min(1.0, 0.45 + 0.19 * n); full = n == 3; sz = 1.35 + 0.05 * n + 0.45 * (min(1.1, grow(f - 14, 4)) if 14 <= f < 22 else 0.0); hx, hy = 66.0, 31.0; life_heart(c, g, hx, hy, sz, fl if f < 22 else lerp(1.0, 0.45, (f - 21) / 3.0), green=max(pop_of(f, b) for b in bites), beat=0.6 if f % 6 == 0 else 0.0)
    for k, b in enumerate(bites):
        heal_crosses(c, g, f, b, hx, hy - 4, count=3, seed=9660 + k); a = f - b
        if 0 <= a <= 2:
            u = (a + 1) / 3.0; m = c.disc(lerp(px, hx, u), lerp(py - 8, hy, u) - 10 * math.sin(u * math.pi), 2.6); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#e09a4a'))
    if 14 <= f < 22:
        q = f - 14; ring(c, g, hx, hy, 17 + q, HOT[0], LG['gold'], 1 - q / 9.0, 1.0); number(c, g, '+1', hx + 1, 9, 2, 0.5 + pop_of(f, 14))
    burst(c, g, f, 14, hx, hy, HOT, LG['gold'], 9668, arm=20, count=16, reach=20); finish(c, g, t, 9669, KG['heal2'] if 'heal2' in KG else LEAFG[1], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Aplastar
def aplastar_frame(f):
    t = f / FRAMES; c, g = blank(); quarry(c, g, t); hit = 8; a = f - hit; fx, base = 44.0, 57.0; y0 = 27.0
    if f < 3 or f >= 19:
        foe_sigil(c, g, fx, 43, t, r=9.0)
    elif a < 0:
        foe_sigil(c, g, fx, 43 + (f - 3), t, r=9.0)
    y = -30.0 if f < 2 else lerp(-30, y0, min(1.0, (f - 2) / 6.0) ** 2.2) if a < 0 else y0 + (1.5 if a == 0 else 0) if f < 17 else lerp(y0, -34, ease_in_out((f - 17) / 6.0)); sh = np.hypot((c.x - fx) / (14 + 12 * max(0.0, min(1.0, (y + 30) / 57.0))), (c.y - base) / 3.0) <= 1; c.put(sh & (((c.x + c.y) % 2) < 1), K['ink'], 0.9)
    if y > -30:
        beat = 1.0 if 0 <= a < 2 else 0.0; life_heart(c, g, fx, y, 4.0, 1.0, beat=beat * 0.4, flash=0.6 if a == 0 else 0.0)
    if 0 <= a < 9:
        for k in range(9):
            q = -1 if k % 2 else 1; l = c.line(fx + q * (10 + k * 3), 58, fx + q * (18 + k * 4 + a), 58 + (k * 3) % 5); c.put(dilate(l) & ~l, K['ink'], 1 - a / 9.0); c.put(l, KG['crim5'], 1 - a / 9.0); g.add(l, LW['crimson'], 1 - a / 9.0)
    dust_puffs(c, fx, 57, f, hit, 14, 30, seed=9671, big=1.3); burst(c, g, f, hit, fx, 55, CRIM, LW['crimson'], 9672, arm=30, count=30, reach=36, gravity=0.14); shake(c, g, 0, 3 if a == 0 else -2 if a == 1 else 1 if a == 2 else 0); finish(c, g, t, 9673, KG['crim4'], GOLD[0], LW['crimson']); return c, g


# ---------------------------------------------------------------------------------------- Banquete
def banquete_frame(f):
    t = f / FRAMES; c, g = blank(); red_chapel(c, g, t); hit = 6; a = f - hit; tb = box(c, 0, 49, AW, 63); c.put(tb, hexc('#8a1e2a')); c.put(box(c, 0, 49, AW, 50), GOLD[1]); c.put(tb & (((c.x + 4) % 16) < 8) & (c.y > 50) & (c.y < 51 + 4 * np.abs(np.sin((c.x + 4) * math.pi / 16))), GOLD[2]); fx, fy = 26.0, 37.0; foe_sigil(c, g, fx, fy, t, r=10.5, hit=a) if a < 3 or f >= 20 else None
    if a >= 3 and f < 20:                                              # what is left of it: a roast on a tray
        k = min(1.0, grow(a - 2, 3)); tr = np.hypot((c.x - fx) / (18 * k), (c.y - 47) / 3.4) <= 1; c.put(outline_mask(tr), K['ink']); c.put(tr, GOLD[1]); c.put(tr & (c.y < 46.5), GOLD[0]); r = (np.hypot((c.x - fx) / (12 * k), (c.y - 41) / (8.5 * k)) <= 1) & (c.y < 47); c.put(outline_mask(r), K['ink']); c.put(r, hexc('#a85a24')); c.put(r & (c.x + 1.5 * c.y < fx + 56), hexc('#e8a452'))
        for sg in (-1, 1):
            q = c.line(fx + sg * 8 * k, 38, fx + sg * 15 * k, 32) | c.line(fx + sg * 8 * k, 39, fx + sg * 15 * k, 33); c.put(dilate(q) & ~q, K['ink']); c.put(q, hexc('#f8f0dc')); c.put(c.disc(fx + sg * 15.5 * k, 32, 1.8), hexc('#f8f0dc'))
    an = -1.5 if a < -2 else -2.0 if a < 0 else 0.1 if a < 4 else -1.5; hx, hy = (50, 40) if a < 0 or a >= 4 else (48, 33)
    if a < 5 or f >= 21:                                               # the cleaver
        co, si = math.cos(an), math.sin(an); u = -((c.x - hx) * co + (c.y - hy) * si) if a >= 0 and a < 4 else (c.x - hx) * co + (c.y - hy) * si; v = -(c.x - hx) * si + (c.y - hy) * co; bl = (u >= 1) & (u <= 25) & (v >= -8) & (v <= 5) & ~((u > 20) & (v < -4)); gr = (u >= -13) & (u < 1) & (np.abs(v - 0) <= 2); m = bl | gr; c.put(outline_mask(m), K['ink']); c.put(bl, K['steel2']); c.put(bl & (v < -5.5), K['white']); c.put(bl & (v > 2.5), K['steel0']); c.put(np.hypot(u - 20, v - 1) < 1.4, K['ink']); c.put(gr, hexc('#5a3420')); c.put(gr & (((u + 20) % 4) < 1), GOLD[1])
    x, y = 67.0, 27.0; k = 0.45 * (min(1.1, grow(f - 12, 4)) if 12 <= f < 21 else max(0.0, (24 - f) / 3.0) if f >= 21 else 0.0); life_heart(c, g, x, y, 1.35 + k, 1.0, beat=0.5 if f % 6 == 0 else 0.0, green=pop_of(f, 12))
    if 9 <= f <= 12:
        u = (f - 9) / 3.0; m = c.disc(lerp(fx, x, u), lerp(38, y, u) - 8 * math.sin(u * math.pi), 3); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#e8a452'))
    if 12 <= f < 21:
        number(c, g, '+4', x, 6, 2, 0.5 + pop_of(f, 12))
    burst(c, g, f, hit, fx, fy, CRIM, LW['crimson'], 9681, arm=20, count=22, reach=20); burst(c, g, f, 12, x, y, HOT, LG['gold'], 9682, arm=18, count=14, reach=18); shake(c, g, 0, 2 if a == 0 else -1 if a == 1 else 0); finish(c, g, t, 9683, KG['crim4'], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Corazón Gigante
def corazon_gigante_frame(f):
    t = f / FRAMES; c, g = blank(); arena_night(c, g, t); beats = (3, 9, 15); n = sum(f >= b for b in beats) if f < 21 else 0; ss = (1.3, 2.1, 3.2, 4.6); last = beats[n - 1] if n else 0; s = ss[0] if n == 0 else lerp(ss[n - 1], ss[n], min(1.12, grow(f - last + 1, 4))); s = lerp(ss[3], ss[0], ease_in_out((f - 20) / 4.0)) if f >= 21 else s
    for k, b in enumerate(beats):
        a = f - b
        if 0 <= a <= 5:
            for q in range(2):
                m = heart_mask(c, 44, 31, s + 0.5 + a * 0.45 + q * 0.5); e = m & ~erode(m); c.put(e, KG['crim5'], 1 - a / 6.0); g.add(e, LW['crimson'], 1.2 * (1 - a / 6.0))
    life_heart(c, g, 44, 31, s, 1.0, beat=0.0, flash=0.35 * max(pop_of(f, b, 3) for b in beats)); burst(c, g, f, 15, 44, 31, HOT, LG['gold'], 9691, arm=30, count=30, reach=42)
    for k, b in enumerate(beats):
        sparks(c, g, f, b, 44, 31, 9692 + k, 12 + 6 * k, (1.2, 3.0), 6, CRIM, LW['crimson'], gravity=0.02)
    if 15 <= f < 21:
        number(c, g, 'x2', 44, 29, 4, 0.8 + pop_of(f, 15))
    shake(c, g, 0, 1 if f in beats else 0); finish(c, g, t, 9695, KG['crim4'], GOLD[0], LW['crimson']); return c, g


# ---------------------------------------------------------------------------------------- Latido del Titán
def latido_del_titan_frame(f):
    t = f / FRAMES; c, g = blank(); beats = (2, 5, 14, 17); near = min((f - b) % FRAMES for b in beats); p = max(0.0, 1 - near / 3.0); x, y = 44.0, 41.0
    c.put(c.y >= 0, hexc('#14101c')); nz = np.sin(c.x * 0.31 + np.sin(c.y * 0.23) * 2) + np.sin(c.y * 0.41 + c.x * 0.11); c.put(nz > 0.5, hexc('#1e1828')); c.put(nz > 1.25, hexc('#2c2438')); c.put((np.abs(nz) < 0.07), hexc('#0a0710'))
    ve = [((44, 34), (40, 22), (30, 14), (26, -2)), ((46, 34), (50, 20), (60, 12), (64, -2)), ((34, 40), (20, 36), (12, 24), (6, -2)), ((54, 40), (68, 36), (76, 24), (82, -2)), ((36, 50), (22, 54), (10, 50), (-2, 56)), ((52, 50), (66, 54), (78, 50), (90, 56))]
    for i, pts in enumerate(ve):                                       # its veins in the rock, and the pulse that climbs them
        for k in range(40):
            u = k / 39.0; q = [((1 - u) ** 3) * pts[0][j] + 3 * u * (1 - u) ** 2 * pts[1][j] + 3 * u * u * (1 - u) * pts[2][j] + u ** 3 * pts[3][j] for j in (0, 1)]; w = 2.6 - 1.4 * u; pu = max(0.0, 1 - min(abs(u * 8 - ((f - b) % FRAMES) - 0.5) for b in beats) / 1.6); m = c.disc(q[0], q[1], w + pu); c.put(m, KG['crim3'] if pu < 0.35 else KG['crim5']); g.add(m, LW['crimson'], 0.05 + 0.16 * pu)
    ho = np.hypot((c.x - x) / 1.2, c.y - y) <= 19; c.put(dilate(dilate(ho)) & ~ho, hexc('#3a3048')); c.put(ho, hexc('#0a0610')); g.add(ho, LW['crimson'], 0.10 + 0.12 * p); life_heart(c, g, x, y, 2.35 + 0.35 * p, 1.0, flash=0.3 * p)
    for i, b in enumerate((3, 9, 15, 21)):
        for sx in (14, 74):
            a = (f - b) % FRAMES
            if a < 12:
                yy = 46 - a * 3.4; m = np.zeros((AH, AW), bool)
                for q in (0, 1):
                    m |= c.line(sx - 5, yy + 4 + q, sx, yy + q) | c.line(sx, yy + q, sx + 5, yy + 4 + q)
                al = 1 - a / 12.0; c.put(dilate(m) & ~m, K['ink'], al); c.put(m, HOT[1] if a > 2 else HOT[0], al); g.add(m, LG['gold'], 1.0 * al)
    shake(c, g, 0, 1 if p >= 1 else 0); finish(c, g, t, 9705, KG['crim4'], GOLD[0], LW['crimson']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v) and v.__module__ == __name__}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
