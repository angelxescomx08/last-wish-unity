"""Animated pixel-art illustrations for the second lot of cards made to break the game (Domain BreakerContent; 88x64, 24 frames at 12 fps, seamless loop), second part:
mana that multiplies and gold that buys everything. The props (the ×, the numbers) come from breaker_art.py.
  sobrecarga            Sobrecarga (duplica tu maná): lightning runs down a coil and every crystal under it splits in two.
  rayo_de_mana          Rayo de Maná (6 por cada maná): a row of crystals feeds, one by one, a ray that gets thicker until it burns the sigil.
  reactor               Reactor (el maná que no gastaste se duplica): a crystal enters the core each time the rings turn and two leave.
  condensar             Condensar (quita un elemento: +maná): the water over a sigil is drawn into a still and falls as crystals.
  invocar_hechizo       Invocar Hechizo (una carta de tantas estrellas como maná): crystals feed a circle; a card rises, with one star for each.
  multi_a_credito       Multi a Crédito (+1 Multi por cada 2 de maná que debas): the red crystals she owes hang from a balance and the × rises at the other end.
  precio_inflado        Precio Inflado (el doble de coste, el triple de números): a card is pumped up; its price doubles, its number triples.
  fundir_el_escudo      Fundir el Escudo (tu escudo se vuelve maná): a shield melts over a fire and drips crystals.
  cheque_en_blanco      Cheque en Blanco (oro por Multi): a cheque is signed, coins fall on it and the × grows.
  moneda_con_filo       Moneda con Filo (el oro que ganas también golpea): a coin with a blade for a rim lands and flies on at the sigil.
  comprar_la_victoria   Comprar la Victoria (paga y ganas): a purse is dropped on the scales; the enemy's eye closes and a laurel lights.
  mercenario            Mercenario (cobra y pega el doble cada turno): coins into a gauntlet, a blow; more coins, a bigger one.
  mercado_negro         Mercado Negro (vende una carta: oro y Multi): under a stall's lamp a card is handed over and becomes coins and an ×.
  bolsillo_ajeno        Bolsillo Ajeno (oro si mata): a cut purse under the sigil pours coins.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, flame
from warrior_art import shake
from rogue_pool_art import mana_drop, dagger, purse, converge
from rogue_pool_art_3 import slash_line, lantern_alley

from rogue_pool_art_6 import back_street, vault, gold_hall
from warrior_pool_art import foe_sigil, shield, armory, KW, LW
from warrior_pool_art_2 import gauntlet, forge_night
from warrior_pool_art_3 import order_hall
from warrior_pool_art_4 import smithy
from mage_pool_art import KG, LG, lerp, smoke, elem_glyph, arcane_hall, wizard_tower, bolt_lightning, drip_cave, ELEM
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB, CRIM_PAL, GOLD_PAL
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from combo_art_3 import face_coin
from strategy_art import sheet, writing, quill
from strategy_art_2 import red_drop, shade_hand
from strategy_art_5 import card
from breaker_art import HOT, box, times, number, multi, pop_of, grow, night


def coin_fall(c, g, f, born, x0, y0, x1, y1, life=6, r=3.4, arc=8.0, spin=1.5):
    """A gold coin on its way; nothing outside its life."""
    a = f - born
    if 0 <= a <= life:
        u = a / float(life); face_coin(c, g, lerp(x0, x1, u), lerp(y0, y1, u) - math.sin(u * math.pi) * arc, u * spin * 2 * math.pi, r, True, 0.35)


def star5(c, x, y, r, ang=0.0):
    pts = []
    for i in range(10):
        q = r if i % 2 == 0 else r * 0.45; an = -math.pi / 2 + ang + i * math.pi / 5; pts.append((x + math.cos(an) * q, y + math.sin(an) * q))
    return c.poly(pts)


def gold_star(c, g, x, y, r, lit=1.0):
    m = star5(c, x, y, r); c.put(outline_mask(m), K['ink'], lit); c.put(m, HOT[1], lit); c.put(m & (c.x + c.y < x + y - 0.5), HOT[0], lit); g.add(m, LG['gold'], 0.5 * lit)


def slot_card(c, g, x, y, s=1.0, a=1.0, kind='attack', **kw):
    if a > 0.02:
        card(c, g, x, y, kind, s, a=a, **kw)


# ---------------------------------------------------------------------------------------- Sobrecarga
def sobrecarga_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); hit = 8; a = f - hit; n = 3; split = 0.0 if a < 1 else grow(a - 1, 4) if f < 21 else max(0.0, (24 - f) / 4.0)
    tw = box(c, 36, 0, 52, 5) | box(c, 40, 5, 48, 11) | c.disc(44, 14, 5); c.put(outline_mask(tw), K['ink']); c.put(tw, STONE[2]); c.put(tw & (c.x < 42), STONE[3]); orb = c.disc(44, 14, 3.6); c.put(orb, VIO[1]); c.put(c.disc(43, 13, 1.6), K['white']); g.add(orb, L['violet'], 0.8 + 0.8 * (abs(a) < 3))
    for i in range(n):
        x = 16 + i * 28; y = 43
        if hit <= f <= hit + 4:
            bolt_lightning(c, g, 44, 16, x, y - 7, 9200 + i * 7 + f, 1 - a / 6.0, 1 + (a < 2), pal=VIO, light=L['violet'])
        if hit - 3 <= f < hit:
            sparks(c, g, f, hit - 3, 44, 14, 9210, 10, (0.5, 1.6), 4, VIO, L['violet'], gravity=0.0)
        d = 6.8 * split
        for sg in ((-1, 1) if split > 0.05 else (0,)):
            mana_drop(c, g, x + sg * d, y + (1.0 if sg else 0) + math.sin((t + i / 3.0) * 2 * math.pi) * 0.8, 2.1 + 0.5 * pop_of(f, hit + 1), 1.0 + pop_of(f, hit))
        burst(c, g, f, hit + 1, x, y, CYA, L['cyan'], 9220 + i, arm=14, count=14, reach=13)
    number(c, g, 'x2', 74, 12, 2, 0.6) if hit + 2 <= f < 22 else None
    shake(c, g, 0, 1 if f == hit else 0); finish(c, g, t, 9224, CYA[1], VIO[0], L['cyan']); return c, g


# ---------------------------------------------------------------------------------------- Rayo de Maná
def rayo_de_mana_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); fx, fy, y = 74.0, 30.0, 30.0; n = 6; used = min(n, max(0, f - 1)) if f < 20 else 0; foe_sigil(c, g, fx, fy, t, r=10.0, hit=(f - 9) % 3 if 9 <= f <= 16 else -99)
    for i in range(n):
        x = 8 + (i % 2) * 7; yy = 14 + (i // 2) * 16
        if i >= used:
            mana_drop(c, g, x, yy, 1.8)
        else:
            a = f - 2 - i
            if 0 <= a <= 2:
                u = (a + 1) / 3.0; mana_drop(c, g, lerp(x, 26, u), lerp(yy, y, u), 1.5)
    w = 0.0 if f < 3 else min(1.0, (f - 2) / 7.0) * 8.5 if f < 17 else max(0.0, 8.5 * (1 - (f - 16) / 4.0)); lens = np.hypot((c.x - 26) * 1.6, c.y - y) <= 8; rim = lens & ~erode(lens); c.put(outline_mask(lens), K['ink']); c.put(rim, GOLD[1]); c.put(erode(lens), CYA[2]); g.add(lens, L['cyan'], 0.3 + w * 0.12)
    if w > 0.3:
        ww = w + 0.8 * np.sin(c.x * 0.8 - f * 2.1); reach = min(1.0, (f - 2) / 3.0) * (fx - 26); m = (c.x >= 28) & (c.x <= 26 + reach) & (np.abs(c.y - y) <= ww); c.put(dilate(m) & ~m & (c.x > 28), CYA[2], 0.8); c.put(m, CYA[1]); c.put(m & (np.abs(c.y - y) <= ww * 0.55), CYA[0]); c.put(m & (np.abs(c.y - y) <= ww * 0.25), K['white']); g.add(m, L['cyan'], 1.0)
        if reach > 40:
            q = c.disc(fx, fy, 4 + w * 0.7); c.put(q, CYA[0], 0.9); c.put(c.disc(fx, fy, 2 + w * 0.4), K['white']); g.add(q, L['cyan'], 1.4); sparks(c, g, f, f - f % 2, fx, fy, 9230 + f // 2, 12, (1.2, 3.0), 5, CYA, L['cyan'], gravity=0.0)
    burst(c, g, f, 16, fx, fy, CYA, L['cyan'], 9240, arm=20, count=20, reach=22); shake(c, g, (f % 2) * 2 - 1 if 9 <= f <= 15 else 0, 0); finish(c, g, t, 9241, CYA[1], VIO[0], L['cyan']); return c, g


# ---------------------------------------------------------------------------------------- Reactor
def reactor_frame(f):
    t = f / FRAMES; c, g = blank(); night(c, g, t, '#0a1020', '#12203a', '#1a2e4c', '#0c1424'); x, y = 44.0, 30.0; hit = 9
    for sx in (-1, 1):
        p = box(c, x + sx * 30 - 3, 6, x + sx * 30 + 3, 54); c.put(outline_mask(p), K['ink']); c.put(p, STONE[1]); c.put(p & (c.x < x + sx * 30 - 1), STONE[2]); pi = box(c, min(x, x + sx * 30), 28, max(x, x + sx * 30), 32); c.put(outline_mask(pi), K['ink']); c.put(pi, STONE[1]); c.put(pi & (c.y < 30), STONE[2])
    hot = max(0.0, 1 - abs(f - hit) / 6.0)
    for k in range(3):                                                 # three rings that never stop
        an = t * 2 * math.pi * (1 if k % 2 == 0 else -1) + k * 1.05; co, si = math.cos(an), math.sin(an); lx, ly = (c.x - x) * co + (c.y - y) * si, -(c.x - x) * si + (c.y - y) * co; rr = np.hypot(lx / 20.0, ly / (6.5 + 2 * k)); m = np.abs(rr - 1) <= 0.085; c.put(dilate(m) & ~m, K['ink'], 0.7); c.put(m, (GOLD[1], CYA[1], GOLD[0])[k]); g.add(m, L['cyan'], 0.35 + 0.5 * hot)
    core = c.disc(x, y, 6.5 + 2.2 * hot + 0.5 * math.sin(t * 8 * math.pi)); c.put(dilate(core) & ~core, CYA[2]); c.put(core, CYA[1]); c.put(c.disc(x, y, 4.4 + 2 * hot), CYA[0]); c.put(c.disc(x, y, 2 + 1.5 * hot), K['white']); g.add(core, L['cyan'], 1.0 + hot)
    if f < hit:
        u = ease_in_out(f / float(hit)); mana_drop(c, g, lerp(2, x - 8, u), 30, 2.0)
    for sg in (-1, 1):
        a = f - hit
        if a >= 0:
            u = ease_out(min(1.0, a / 8.0)); mana_drop(c, g, lerp(x + 6, 80 if a < 10 else 80 + (a - 9) * 3, u), lerp(30, 30 + sg * 12, u), 2.0 + 0.4 * pop_of(f, hit))
    burst(c, g, f, hit, x, y, CYA, L['cyan'], 9251, arm=22, count=18, reach=26); finish(c, g, t, 9252, CYA[1], GOLD[0], L['cyan']); return c, g


# ---------------------------------------------------------------------------------------- Condensar
def condensar_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); fx, fy = 17.0, 26.0; bx, by = 58.0, 19.0; foe_sigil(c, g, fx, fy, t, r=11.0, hit=f - 2 if f < 7 else -99)
    for i in range(6):                                                 # its six stacks of water leave it one by one
        an = i * math.pi / 3 + t * 2 * math.pi; h = 2 + i * 2; a = f - h
        if a < 0:
            elem_glyph(c, g, fx + math.cos(an) * 14, fy + math.sin(an) * 14, 'water', 0.9)
        elif a < 5:
            u = ease_in_out(a / 4.0); elem_glyph(c, g, lerp(fx + 12, bx - 5, u), lerp(fy, by, u) - math.sin(u * math.pi) * 14, 'water', 0.9)
    lvl = min(1.0, max(0.0, (f - 5) / 9.0)) if f < 20 else max(0.0, 1 - (f - 19) / 4.0); bl = c.disc(bx, by, 10.5); nk = box(c, bx - 2, by + 9, bx + 2, by + 17); st = box(c, bx - 14, by + 1, bx - 11, 57) | box(c, bx + 11, by + 1, bx + 14, 57) | box(c, bx - 14, by + 1, bx + 14, by + 3); c.put(outline_mask(st), K['ink']); c.put(st, GOLD[2]); c.put(st & (c.x < bx - 12), GOLD[1])
    m = bl | nk; c.put(outline_mask(m), K['ink']); c.put(m, hexc('#16263e')); wt = m & (c.y > by + 10 - 18 * lvl + np.sin(c.x * 0.7 + f)); c.put(wt, ELEM['water'][0][2]); c.put(wt & (c.y < by + 12 - 18 * lvl), ELEM['water'][0][4]); g.add(wt, LG['aqua'], 0.6); c.put(m & ~erode(m), hexc('#9fc4e8')); c.put(c.disc(bx - 4, by - 4, 1.6), K['white'])
    for i in range(2):                                                 # and fall as mana
        born = 12 + i * 4; a = f - born
        if 0 <= a:
            y = lerp(by + 18, 53, min(1.0, (a / 3.0) ** 2)); mana_drop(c, g, bx + (-7 + i * 14) * min(1.0, a / 4.0), y, 1.9 if f < 22 else 1.9 * (24 - f) / 2.0); burst(c, g, f, born + 3, bx - 7 + i * 14, 53, CYA, L['cyan'], 9261 + i, arm=9, count=8, reach=9)
    finish(c, g, t, 9264, CYA[1], GOLD[0], L['cyan']); return c, g


# ---------------------------------------------------------------------------------------- Invocar Hechizo
def invocar_hechizo_frame(f):
    t = f / FRAMES; c, g = blank(); arcane_hall(c, g, t); x, y = 44.0, 52.0; hit = 9
    for i in range(6):
        an = i * math.pi / 3 + 0.5; px, py = x + math.cos(an) * 34, 34 + math.sin(an) * 22; a = f - 1 - i
        if f >= 21 or a < 0:
            mana_drop(c, g, px, py, 1.6)
        elif a < 4:
            u = ease_in_out(a / 3.0); mana_drop(c, g, lerp(px, x, u), lerp(py, y, u), 1.6)
    for r, w in ((26, 0.8), (20, 0.6)):
        m = np.abs(np.hypot((c.x - x) / 1.0, (c.y - y) * 3.0) - r) <= w * 1.6; c.put(m, VIO[1]); g.add(m, L['violet'], 0.7 + 0.8 * (hit <= f < 14))
    if f >= hit - 2 and f < 22:
        a = f - hit + 2; k = min(1.0, a / 5.0); m = (np.abs(c.x - x) <= 13 + 2 * math.sin(f)) & (c.y < y); al = 0.5 * (1 - abs(k - 0.4)); c.put(m & (((c.x + c.y) % 2) < 1), VIO[1], al); g.add(m, L['violet'], 0.35 * al)
    a = f - hit
    if a >= 0:
        u = ease_out(min(1.0, a / 5.0)); yy = lerp(58, 33, u) + 0.9 * math.sin(t * 4 * math.pi); al = 1.0 if f < 21 else (24 - f) / 3.0; card(c, g, x, yy, 'power', 1.9, a=al, lit=0.5, f=f, w=math.cos((1 - u) * math.pi * 1.5) if a < 5 else 1.0, frame=HOT[1] if f >= 18 else None)
        for i in range(6):                                             # a star for each crystal
            b = hit + 3 + i
            if f >= b:
                gold_star(c, g, x - 20 + i * 8, 9 + abs(i - 2.5) * 0.9, 3.4 + 1.6 * pop_of(f, b, 4), al)
    burst(c, g, f, hit, x, 40, VIO, L['violet'], 9271, arm=18, count=18, reach=26); finish(c, g, t, 9272, VIO[0], GOLD[0], L['violet']); return c, g


# ---------------------------------------------------------------------------------------- Multi a Crédito
def multi_a_credito_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); px, py = 44.0, 12.0; n = 1 + sum(f >= h for h in (3, 7, 11)) if f < 21 else 1; tgt = [0.0, 0.07, 0.17, 0.27, 0.37]; last = max([0] + [h for h in (3, 7, 11) if f >= h]); k = min(1.0, (f - last) / 3.0); ang = lerp(tgt[n - 1] if n > 1 else 0.07, tgt[n], ease_out(k)) if f < 21 else lerp(0.37, 0.07, (f - 20) / 4.0)
    po = box(c, px - 2, py, px + 2, 55) | box(c, px - 12, 55, px + 12, 58) | c.disc(px, py - 1, 3); c.put(outline_mask(po), K['ink']); c.put(po, GOLD[2]); c.put(po & (c.x < px), GOLD[1]); co, si = math.cos(ang), math.sin(ang); lx, ly, rx, ry = px - 27 * co, py + 27 * si, px + 27 * co, py - 27 * si
    b = dilate(c.line(lx, ly, rx, ry)); c.put(outline_mask(b), K['ink']); c.put(b, GOLD[1]); c.put(b & ~shift(b, 0, 1), GOLD[0])
    for ex, ey in ((lx, ly), (rx, ry)):
        for sg in (-1, 1):
            l = c.line(ex, ey, ex + sg * 11, ey + 17); c.put(l, STONE[3])
        pa = (np.abs(c.x - ex) <= 12) & (c.y >= ey + 17) & (c.y <= ey + 17 + 3.5 * np.sqrt(np.clip(1 - ((c.x - ex) / 12.5) ** 2, 0, None))); c.put(outline_mask(pa), K['ink']); c.put(pa, GOLD[1]); c.put(pa & (c.y < ey + 18), GOLD[0])
    for i in range(n):                                                 # what she owes weighs, and lifts the ×
        h = (0, 3, 7, 11)[i]; a = f - h; dy = -26 * (1 - min(1.0, a / 2.0)) ** 2 if i and a < 2 else 0; red_drop(c, g, lx - 6 + (i % 3) * 6 if i < 3 else lx, ly + 11.5 - (9 if i == 3 else 0) + dy, 1.5)
    times(c, g, rx, ry + 8, 0.72 + 0.22 * n + 0.3 * max(pop_of(f, h) for h in (3, 7, 11)), 0.4 + 0.15 * n)
    for i, h in enumerate((3, 7, 11)):
        burst(c, g, f, h + 1, rx, ry + 8, HOT, LG['gold'], 9281 + i, arm=8 + 3 * i, count=7, reach=10); burst(c, g, f, h + 1, lx, ly + 11, CRIM, LW['crimson'], 9285 + i, arm=6, count=5, reach=8)
    finish(c, g, t, 9289, KG['crim4'], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Precio Inflado
def precio_inflado_frame(f):
    t = f / FRAMES; c, g = blank(); lantern_alley(c, g, t); pumps = (3, 7, 11); hit = last_hit(f, pumps); n = sum(f >= h for h in pumps) if f < 21 else 0; sz = 1.45 + 0.28 * n if f < 21 else lerp(2.29, 1.45, (f - 20) / 4.0); wob = 0.16 * math.exp(-max(0, hit) * 0.6) if hit >= 0 and f < 21 else 0; x, y = 57.0, 32.0
    dn = 1.0 if any(f in (h - 1, h) for h in pumps) else 0.0; bx, by = 16, 57; bd = box(c, bx - 6, by - 16, bx + 6, by); c.put(outline_mask(bd), K['ink']); c.put(bd, KW['crim2'] if 'crim2' in KW else KG['crim2']); c.put(bd & (c.x < bx - 2), KG['crim3']); c.put(box(c, bx - 6, by - 16, bx + 6, by - 14), GOLD[1]); rd = box(c, bx - 1, by - 30 + 9 * dn, bx + 1, by - 16); ha = box(c, bx - 8, by - 33 + 9 * dn, bx + 8, by - 30 + 9 * dn); c.put(outline_mask(rd | ha), K['ink']); c.put(rd, K['steel3']); c.put(ha, hexc('#8a5636')); c.put(ha & (c.y < by - 31 + 9 * dn), hexc('#c48a52'))
    hs = np.zeros((AH, AW), bool)
    for i in range(30):
        u = i / 29.0; hs |= c.disc(lerp(bx + 6, x - 6 * sz, u), by - 4 + 3.0 * math.sin(u * math.pi) - 14 * u * u, 1.1 + 1.0 * max(0.0, 1 - abs(u - (hit + 1) / 3.0) * 6) * (0 <= hit <= 2))
    c.put(outline_mask(hs), K['ink']); c.put(hs, hexc('#5a3420')); card(c, g, x, y, 'attack', sz * (1 + wob), w=1.0 + wob + 0.06 * n, lit=0.2 + 0.2 * n, f=f)
    pc = c.disc(x - 6 * sz, y - 8 * sz, 5.8); c.put(outline_mask(pc), K['ink']); c.put(pc, KG['aqua1']); c.put(pc & ~erode(pc), CYA[1]); number(c, g, '2' if n >= 2 else '1', x - 6 * sz + 0.5, y - 8 * sz, 1, 0.3, (K['white'], K['white'], CYA[1], K['ink'])); number(c, g, '24' if n == 3 else '8', x + 1, y + 9.4 * sz - 2, 2, 0.4 + 0.8 * pop_of(f, 11))
    for i, h in enumerate(pumps):
        burst(c, g, f, h, x, y, HOT, LG['gold'], 9291 + i, arm=8 + i * 7, count=6 + 5 * i, reach=18 + i * 6)
    finish(c, g, t, 9295, GOLD[0], CYA[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Fundir el Escudo
def fundir_el_escudo_frame(f):
    t = f / FRAMES; c, g = blank(); forge_night(c, g, t); x, y = 44.0, 19.0; k = 0.0 if f < 3 else min(1.0, (f - 3) / 12.0) if f < 20 else max(0.0, 1 - (f - 19) / 4.0); full = f < 20
    for i in range(5):
        flame(c, g, 28 + i * 8, 60, 13 + 4 * math.sin(i * 2 + t * 4 * math.pi), 6, t, i * 0.21)
    c2, g2 = blank(); shield(c2, g2, x, y, W=11.5, H=30.0, gem_gain=1.0); cut = y + 17 - 28 * k + 2.2 * np.sin(c.x * 0.9) + 1.5 * np.sin(c.x * 0.45 + 1); keep = (c.y < cut) & (c2.px[..., 3] > 0); c.put(dilate(keep) & ~keep & (c.y < cut + 1), K['ink'])
    for cv, src in ((c, c2), (g, g2)):
        cv.px[keep] = src.px[keep]
    ed = keep & ~shift(keep, 0, -2); c.put(ed & (k > 0.02), HOT[1]); c.put(ed & ~shift(keep, 0, -1) & (k > 0.02), HOT[0]); g.add(ed, LG['gold'], 1.3 if k > 0.02 else 0)
    for i in range(6):                                                 # it drips, and each drop sets as mana
        b = 4 + i * 2; a = f - b; dx = (-9, 7, -3, 10, 2, -6)[i]
        if 0 <= a <= 3:
            yy = lerp(y + 10 - i * 2, 47, (a / 3.0) ** 2); m = c.disc(x + dx, yy, 1.7) | (box(c, x + dx, yy - 4, x + dx, yy)); c.put(m, HOT[1] if a < 2 else CYA[1]); g.add(m, LG['gold'], 1.0)
        tx = 13 + i * 12.4
        if a > 3 and full:
            u = min(1.0, (a - 3) / 3.0); mana_drop(c, g, lerp(x + dx, tx, u), lerp(47, 47, u) - math.sin(u * math.pi) * 9, 1.8)
        burst(c, g, f, b + 6, tx, 47, CYA, L['cyan'], 9301 + i, arm=7, count=5, reach=7)
    finish(c, g, t, 9308, CYA[1], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Cheque en Blanco
def cheque_en_blanco_frame(f):
    t = f / FRAMES; c, g = blank(); night(c, g, t, '#1a0f16', '#2a1820', '#3a2228', '#4a2a22', 44); x, y = 38.0, 37.0; m = c.poly([(6, 24), (68, 21), (72, 50), (9, 54)]); c.put(shift(outline_mask(m), 1, 2), K['ink'], 0.5); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#e6efdc')); c.put(m & (((c.x * 0.5 + c.y) % 6) < 1), hexc('#c4dcc0')); i = erode(erode(m)); c.put(erode(m) & ~i, hexc('#4a8a5a'))
    face_coin(c, g, 15, 30, 0.0, 4.2, True, 0.2); c.put(box(c, 23, 28, 44, 28), hexc('#6a8a6e')); bx = box(c, 49, 26, 66, 34); c.put(bx, hexc('#ffffff')); c.put(bx & ~erode(bx), hexc('#4a8a5a')); sg = 1 <= f < 22; u = min(1.0, max(0.0, (f - 1) / 6.0)); xs = 26 + 30 * u; s = (np.abs(c.y - (45 - (c.x - 26) * 0.05 + 2.2 * np.sin(c.x * 0.95) + 0.8 * np.sin(c.x * 0.37))) <= 0.75) & (c.x >= 26) & (c.x <= xs)
    if sg:
        c.put(s, hexc('#2a1a6a')); quill(c, g, xs if f < 8 else lerp(56, 76, min(1.0, (f - 8) / 4.0)), 45 + 2.2 * math.sin(xs * 0.95) if f < 8 else lerp(44, 56, min(1.0, (f - 8) / 4.0)), -0.9)
    c.put(box(c, 24, 48, 58, 48), hexc('#6a8a6e')); pays = (9, 11, 13, 15)
    for k, b in enumerate(pays):
        coin_fall(c, g, f, b - 3, 20 + k * 12, -6, 57, 30, 3, 3.6, 0); burst(c, g, f, b, 57, 30, HOT, LG['gold'], 9311 + k, arm=7, count=6, reach=9)
    n = sum(f >= b for b in pays) if f < 22 else 0
    if n:
        number(c, g, str(50 * n), 57.5, 30, 1, 0.4)
    multi(c, g, 1 + n, 70, 11, 2, 0.4, max(pop_of(f, b) for b in pays) if n else 0.0); finish(c, g, t, 9318, GOLD[0], hexc('#78e090'), LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Moneda con Filo
def moneda_con_filo_frame(f):
    t = f / FRAMES; c, g = blank(); back_street(c, g, t); fx, fy = 70.0, 24.0; hit = 13; foe_sigil(c, g, fx, fy, t, r=11.0, hit=f - hit); px, py = 17, 46; purse(c, g, px, py - 6, 1.0, 1.0, open_=True, size=1.3)
    def blade_coin(x, y, ph, r=7.5, spin=0.0):
        n = 10
        for i in range(n):                                             # the rim is a saw of small blades
            an = i * 2 * math.pi / n + spin; w = 0.42; p = c.poly([(x + math.cos(an) * (r + 5), y + math.sin(an) * (r + 5)), (x + math.cos(an + w) * (r - 1), y + math.sin(an + w) * (r - 1)), (x + math.cos(an - w * 0.5) * (r - 1), y + math.sin(an - w * 0.5) * (r - 1))]); c.put(outline_mask(p), K['ink']); c.put(p, K['steel3']); c.put(p & (c.x + c.y < x + y), K['white']); g.add(p, L['white'], 0.12)
        face_coin(c, g, x, y, ph, r, True, 0.5)
    if f < 7:
        u = f / 6.0; blade_coin(lerp(40, 28, u), lerp(-14, 40, u * u), 0.0, 7.5, f * 0.9)
    elif f < hit:
        u = (f - 7) / float(hit - 7); x, y = lerp(28, fx, u), lerp(40, fy, u) - math.sin(u * math.pi) * 10
        for k in (2, 1):
            uu = max(0.0, u - k * 0.12); xx, yy = lerp(28, fx, uu), lerp(40, fy, uu) - math.sin(uu * math.pi) * 10; m = np.abs(np.hypot(c.x - xx, c.y - yy) - 9) <= 1.0; c.put(m, GOLD[0], 0.35 / k); g.add(m, LG['gold'], 0.5 / k)
        blade_coin(x, y, 0.0, 7.5, f * 1.1)
    elif f < 20:
        a = f - hit; blade_coin(fx + 0.5 * math.sin(f * 3), fy, 0.0, 7.5, f * 1.3 if a < 4 else 4) if a < 5 else None; slash_line(c, g, fx, fy, -0.7, 26, 4.5 * (1 - a / 7.0), GOLD_PAL, LG['gold'], 1 - a / 8.0)
    burst(c, g, f, 6, 28, 42, HOT, LG['gold'], 9321, arm=11, count=10, reach=12); burst(c, g, f, hit, fx, fy, HOT, LG['gold'], 9322, arm=22, count=24, reach=22); number(c, g, '+12', 22, 17, 2, 0.4) if 7 <= f < 21 else None; shake(c, g, 1 if f == hit else -1 if f == hit + 1 else 0, 0); finish(c, g, t, 9323, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Comprar la Victoria
def comprar_la_victoria_frame(f):
    t = f / FRAMES; c, g = blank(); gold_hall(c, g, t); hit = 7; a = f - hit; px, py = 44.0, 14.0; ang = 0.26 if a < 0 else lerp(0.26, -0.30, ease_out(min(1.0, a / 3.0))) if f < 20 else lerp(-0.30, 0.26, ease_in_out((f - 19) / 5.0)); won = f >= hit + 2 and f < 21
    po = box(c, px - 1, py, px + 1, 56) | box(c, px - 10, 56, px + 10, 59) | c.disc(px, py - 1, 3); co, si = math.cos(ang), math.sin(ang); lx, ly, rx, ry = px - 25 * co, py + 25 * si, px + 25 * co, py - 25 * si; b = dilate(c.line(lx, ly, rx, ry)); m = po | b; c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1]); c.put(m & ~shift(m, 1, 1), GOLD[0])
    for ex, ey in ((lx, ly), (rx, ry)):
        for sg in (-1, 1):
            c.put(c.line(ex, ey, ex + sg * 12, ey + 22), GOLD[1])
        pa = (np.abs(c.x - ex) <= 13) & (c.y >= ey + 22) & (c.y <= ey + 22 + 4 * np.sqrt(np.clip(1 - ((c.x - ex) / 13.5) ** 2, 0, None))); c.put(outline_mask(pa), K['ink']); c.put(pa, GOLD[1]); c.put(pa & (c.y < ey + 23), GOLD[0])
    dy = 0 if a >= 0 else -34 * (1 - f / float(hit)) ** 1.2
    if f < 21:
        m = c.disc(lx, ly + 15 + dy, 7.2) | c.poly([(lx - 3, ly + 9 + dy), (lx + 3, ly + 9 + dy), (lx + 5, ly + 4 + dy), (lx - 5, ly + 4 + dy)]); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#7a4a2c')); c.put(m & (c.x + c.y < lx + ly + 13 + dy), hexc('#a86a3c')); c.put(m & (np.abs(c.y - (ly + 9 + dy)) < 1), GOLD[0]); face_coin(c, g, lx, ly + 16 + dy, 0, 3.6, True, 0.5)
        for k in range(3):
            face_coin(c, g, lx - 8 + k * 8, ly + 20 + dy, 0, 2.4, True, 0.3)
    c2, g2 = blank(); foe_sigil(c2, g2, rx, ry + 12, t, r=9.0); al = 1.0 if not won else 0.28; m = c2.px[..., 3] > 0; c.put(m & True, K['ink'], 0.0); c.px[m] = c.px[m] * (1 - al) + c2.px[m] * al; g.px += g2.px * al
    if won:                                                            # it takes the money and goes
        for sg in (-1, 1):
            for k in range(5):
                an = math.pi / 2 + sg * (0.35 + k * 0.42); qx, qy = rx + math.cos(an) * 13, ry + 11 + math.sin(an) * 13; lf = ((c.x - qx) * math.cos(an + sg * 1.2) + (c.y - qy) * math.sin(an + sg * 1.2)); wv = (-(c.x - qx) * math.sin(an + sg * 1.2) + (c.y - qy) * math.cos(an + sg * 1.2)); m = (lf / 4.0) ** 2 + (wv / 1.7) ** 2 <= 1; c.put(outline_mask(m), K['ink']); c.put(m, HOT[1]); c.put(m & (wv < 0), HOT[0]); g.add(m, LG['gold'], 0.6)
        gold_star(c, g, rx, ry + 11, 5.5 + 2 * pop_of(f, hit + 2))
    burst(c, g, f, hit, lx, ly + 18, HOT, LG['gold'], 9331, arm=12, count=14, reach=14); burst(c, g, f, hit + 2, rx, ry + 11, HOT, LG['gold'], 9332, arm=20, count=20, reach=22); finish(c, g, t, 9333, GOLD[0], VIO[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Mercenario
def mercenario_frame(f):
    t = f / FRAMES; c, g = blank(); armory(c, g, t); fx, fy = 70.0, 30.0; blows = (5, 12, 19); hit = last_hit(f, blows); foe_sigil(c, g, fx, fy, t, r=11.0, hit=hit); gx, gy = 22.0, 42.0
    for i, b in enumerate(blows):                                      # one coin, two coins, four coins
        n = 2 ** i
        for k in range(n):
            coin_fall(c, g, f, b - 5 + (k % 2), 8 + k * 9, -6 - (k // 2) * 6, gx - 3 + (k % 3) * 3, gy - 6, 2, 3.4, 0)
        a = f - b
        if 0 <= a <= 5:
            s = 1 + 0.55 * i; slash_line(c, g, fx - 2, fy, -0.5 + 0.5 * (i % 2) * 2, 15 * s, 3.0 * s * (1 - a / 6.0), CRIM_PAL if i < 2 else GOLD_PAL, LW['crimson'] if i < 2 else LG['gold'], 1 - a / 7.0)
        burst(c, g, f, b, fx, fy, CRIM if i < 2 else HOT, LW['crimson'] if i < 2 else LG['gold'], 9341 + i, arm=9 + 8 * i, count=9 + 7 * i, reach=11 + 7 * i)
    near = min(((b - f) % FRAMES, i) for i, b in enumerate(blows)); w = near[0]; i = near[1]; sw = 1.0 if hit in (0, 1) else 0.0; ang = -2.0 if not sw else 0.25; L0 = 26 + 4 * i; hx, hy = (gx + 6, gy - 8) if not sw else (gx + 12, gy - 9)
    co, si = math.cos(ang), math.sin(ang); u = (c.x - hx) * co + (c.y - hy) * si; v = -(c.x - hx) * si + (c.y - hy) * co; bl = (u >= 2) & (u <= L0) & (np.abs(v) <= 2.6 * np.clip((L0 - u) / 5.0, 0, 1)); gd = (np.abs(u) <= 1.3) & (np.abs(v) <= 6); gr = (u > -8) & (u < 0) & (np.abs(v) <= 1.3); m = bl | gd | gr; c.put(outline_mask(m), K['ink']); c.put(bl, K['steel2']); c.put(bl & (v < 0), K['steel4']); c.put(gd, GOLD[1]); c.put(gr, hexc('#5a3420')); g.add(bl, L['white'], 0.12 + 0.3 * sw)
    pl = c.poly([(gx - 13, gy + 2), (gx + 9, gy + 2), (gx + 7, gy + 8), (gx - 10, gy + 8)]); fi = np.zeros_like(pl)
    for k in range(4):
        fi |= c.disc(gx + 9 + (k % 2), gy + 2 + k * 1.5, 1.8)
    th = c.disc(gx - 12, gy, 2.2); cf = c.poly([(gx - 9, gy + 8), (gx + 6, gy + 8), (gx + 9, 63), (gx - 12, 63)]); m = pl | fi | th | cf; c.put(outline_mask(m), K['ink']); c.put(m, K['steel1']); c.put(m & (c.x + c.y * 0.4 < gx + gy * 0.4), K['steel3']); c.put(cf & (np.abs(c.y - gy - 10) < 1), GOLD[1]); c.put(cf & (((c.y - gy) % 5) < 1), K['steel0'])
    if hit >= 0 or w <= 3:
        nn = min(3, i + 1)
        for k in range(nn):
            face_coin(c, g, gx - 6 + k * 5, gy + 1, 0, 2.8, True, 0.3)
    shake(c, g, 1 if f == 19 else -1 if f == 20 else 0, 0); finish(c, g, t, 9348, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Mercado Negro
def mercado_negro_frame(f):
    t = f / FRAMES; c, g = blank(); lantern_alley(c, g, t); aw = box(c, 0, 0, AW, 9); st = (np.floor((c.x + 4) / 9) % 2) < 1; ed = (c.y <= 9 + 3 * np.abs(np.sin((c.x + 4) * math.pi / 9))); c.put(ed, K['ink']); m = ed & (c.y < 9 + 2.4 * np.abs(np.sin((c.x + 4) * math.pi / 9)) - 0.6); c.put(m & st, hexc('#3a1a5c')); c.put(m & ~st, hexc('#7a5a9a')); tb = box(c, 0, 49, AW, 63); c.put(tb, hexc('#3a2218')); c.put(box(c, 0, 49, AW, 50), hexc('#8a5636')); c.put(tb & (((c.x + 3) % 14) < 1), hexc('#24140f'))
    lx, ly = 44, 17; c.put(c.line(lx, 9, lx, ly - 4), K['ink']); lm = c.disc(lx, ly, 4.2); c.put(outline_mask(lm), K['ink']); c.put(lm, HOT[1]); c.put(c.disc(lx, ly, 2.2), HOT[0]); g.add(lm, LG['gold'], 1.0 + 0.15 * math.sin(t * 6 * math.pi)); li = (c.y > ly + 3) & (c.y < 49) & (np.abs(c.x - lx) < 6 + (c.y - ly) * 0.75) & (((c.x + c.y) % 2) < 1); c.put(li, hexc('#ffc24a'), 0.16); hit = 9; a = f - hit
    shade_hand(c, g, 66 if f < 14 else lerp(66, 96, min(1.0, (f - 14) / 4.0)) if f < 20 else lerp(96, 66, (f - 20) / 4.0), 39, 1.1)
    if a < 0:
        u = ease_in_out(min(1.0, max(0.0, (f - 2) / 6.0))); card(c, g, lerp(18, 60, u), lerp(37, 32, u) - 4 * math.sin(u * math.pi), 'skill', 1.35, lit=0.3, f=f)
        for k in range(3):
            gold_star(c, g, lerp(18, 60, u) - 6 + k * 6, lerp(37, 32, u) - 15 - 4 * math.sin(u * math.pi), 2.6)
    for k in range(5):
        coin_fall(c, g, f, hit + k, 60, 30, 10 + k * 7, 46, 5, 3.4, 13); b = hit + k + 5
        if b < f < 23:
            face_coin(c, g, 10 + k * 7, 46, 0, 3.4, True, 0.3)
    if a >= 1 and f < 23:
        u = ease_out(min(1.0, (a - 1) / 5.0)); multi(c, g, 4, lerp(60, 22, u), lerp(30, 27, u), 2, 0.5, pop_of(f, hit + 6))
    burst(c, g, f, hit, 60, 31, HOT, LG['gold'], 9351, arm=16, count=16, reach=18); finish(c, g, t, 9352, GOLD[0], VIO[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Bolsillo Ajeno
def bolsillo_ajeno_frame(f):
    t = f / FRAMES; c, g = blank(); back_street(c, g, t); hit = 6; a = f - hit; fx, fy = 46.0, 17.0; foe_sigil(c, g, fx, fy, t, r=11.0, hit=a)
    px, py = 46.0, 33.0; sw = math.sin(max(0, a) * 1.3) * 2.0 * math.exp(-max(0, a) * 0.2); l = c.line(px, fy + 11, px + sw * 0.5, py); c.put(l, GOLD[2]); m = c.disc(px + sw, py + 6, 7.4) | c.poly([(px - 3 + sw, py), (px + 3 + sw, py), (px + 5 + sw, py - 4), (px - 5 + sw, py - 4)]); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#6a2a4a')); c.put(m & (c.x + c.y < px + sw + py + 3), hexc('#a04a70')); c.put(m & (np.abs(c.y - py) < 1), GOLD[0])
    if a >= 0 and f < 22:                                              # the cut at the bottom, and what falls out
        cu = c.poly([(px + sw - 5, py + 8), (px + sw + 5, py + 7), (px + sw + 2, py + 13), (px + sw - 2, py + 13)]); c.put(cu, K['ink']); g.add(cu, LG['gold'], 0.8)
        for k in range(9):
            b = hit + 1 + k; e = f - b
            if 0 <= e:
                tx = 46 + (-24, 12, -8, 25, 0, -17, 18, -30, 6)[k]; u = min(1.0, e / 5.0); y = lerp(py + 12, 56, u * u); face_coin(c, g, lerp(px, tx, u), y, e * 0.9 if u < 1 else 0.0, 3.2, True, 0.4)
                burst(c, g, f, b + 5, tx, 56, HOT, LG['gold'], 9361 + k, arm=4, count=3, reach=5)
    if -4 <= a < 0:
        u = (a + 4) / 4.0; dagger(c, g, lerp(-6, 26, u), lerp(58, 46, u), -0.35, 0.62, t)
    if 0 <= a <= 5:
        slash_line(c, g, px, py + 8, -0.32, 30, 3.8 * (1 - a / 6.0), (K['cyan1'], K['cyan2'], K['cyan4'], K['white']), L['cyan'], 1 - a / 7.0); dagger(c, g, 62 + a * 3, 36 - a, -0.35, 0.62, t) if a < 3 else None
    burst(c, g, f, hit, px, py + 9, HOT, LG['gold'], 9371, arm=12, count=10, reach=13); finish(c, g, t, 9372, GOLD[0], KG['crim4'], LG['gold']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v) and v.__module__ == __name__}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
