"""Animated pixel-art illustrations for the strategy cards (Domain StrategyContent; 88x64, 24 frames at 12 fps, seamless loop), fifth
part: the rogue's Falsificadora (a false copy = a card with a dotted edge whose ink runs), La Bestia (never seen whole: black fur, ivory and a
red eye with a gold slit), El Acaparador and the support cards.
  copia_barata             Copia Barata (copia falsa de tu última carta): a stamp comes down beside a card and leaves a worse one.
  gemelas_sospechosas      Gemelas Sospechosas (7 más por cada repetida): the same card again and again, and every twin throws its dagger.
  firma_falsa              Firma Falsa (tus copias falsas cuestan 0): a quill signs a false card and its price drops to nothing.
  obra_maestra             Obra Maestra (las demás son copias de ella): the picture on the easel gets painted over every card around it.
  garra_de_la_bestia       Garra de la Bestia: a paw comes out of the dark and leaves three cuts in the air.
  colmillo_de_la_bestia    Colmillo de la Bestia (te curas 2): jaws close on a sigil and what they take goes to her heart.
  cola_de_la_bestia        Cola de la Bestia: a tail of plates sweeps round and stands as a wall.
  ojo_de_la_bestia         Ojo de la Bestia (los Ataques que robes cuestan 0): the eye opens and the red cards it looks at lose their price.
  corazon_de_la_bestia     Corazón de la Bestia (te curas 8): a black heart in its cage of ribs beats, and hers fills up.
  todo_sirve               Todo Sirve (1 más por cada 4 cartas): a shield nailed together out of everything she kept.
  torre_de_cartas          Torre de Cartas (1 de daño por carta): a house of cards goes up, leans over and falls on a sigil.
  acaparar                 Acaparar (te llevas toda la recompensa): three cards on offer and a sack that takes them all.
  biblioteca_infinita      Biblioteca Infinita (1 más por cada 10): shelves without end slide by and cards leave them on their own.
  nudo_en_el_panuelo       Nudo en el Pañuelo (vuelve y cuesta 1 menos): a handkerchief knots itself round a card and opens again.
  brujula_vieja            Brújula Vieja (elige 1 de 4): the needle hunts between four cards and one of them turns.
  revolver_la_ceniza       Revolver la Ceniza (recupera una carta agotada): a poker stirs the ash and a burnt card puts itself together.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, ellipse_ring, flame
from warrior_art import shake
from rogue_pool_art import mana_drop
from rogue_pool_art_2 import paint_card
from rogue_pool_art_3 import card_table, night_forest
from rogue_pool_art_4 import attic, mirror_hall
from rogue_pool_art_5 import cellar
from warrior_pool_art import foe_sigil, KW, LW, life_heart
from warrior_pool_art_2 import dark_wood
from warrior_pool_art_4 import ward_n
from mage_pool_art import KG, LG, lerp, smoke, night_badlands, sea_cliff, drip_cave
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from strategy_art import SILVER, LSILVER, SHEET, quill
from strategy_art_2 import digits
from strategy_art_3 import axes, metal

FUR = (hexc('#56384e'), hexc('#34202f'), hexc('#1a0f1a'))
IVORY = (hexc('#fffaf0'), hexc('#efe4c8'), hexc('#a8906c'))
TYPES = {'attack': (hexc('#5a1020'), KW['crim3'], KW['crim5']), 'skill': (hexc('#16305e'), BLUE[1], BLUE[0]), 'power': (hexc('#3a1a66'), K['violet3'], K['violet4'])}


def card(c, g, x, y, kind='attack', s=1.0, ang=0.0, w=1.0, a=1.0, false=0.0, lit=0.2, f=0, frame=None, keep=None):
    """A card drawn large: gold edge, its type's colour, a sign in the middle. false 0..1 = a cheap copy: dotted edge, paler ink, drips."""
    co, si = math.cos(ang), math.sin(ang); dx, dy = c.x - x, c.y - y; sw = s * max(0.10, abs(w)); lx, ly = (dx * co + dy * si) / sw, (-dx * si + dy * co) / s; m = (np.abs(lx) <= 6) & (np.abs(ly) <= 8.6) & ~((np.abs(lx) > 5.2) & (np.abs(ly) > 7.8))
    if keep is not None:
        m &= keep
    dark, mid, hi = TYPES[kind]; c.put(outline_mask(m) if keep is None else outline_mask(m) & keep, K['ink'], a); c.put(m, GOLD[1] if frame is None else frame, a); c.put(m & (lx + ly < -6), GOLD[0], a); i = m & (np.abs(lx) <= 4.7) & (np.abs(ly) <= 7.3); c.put(i, dark, a); c.put(i & (lx + ly * 0.6 < 0.4), mid, 0.45 * a)
    if false > 0:                                                      # the edge does not hold
        d = m & ~i & ((np.floor((lx - ly) * 0.75 + 40) % 2) == 0); c.put(d, hexc('#6b4a22'), false * a); wob = 0.5 * np.sin(ly * 1.3)
    else:
        wob = 0.0
    px, py = lx + wob, ly
    if kind == 'attack':
        sg = ((np.abs(px + py * 0.7) <= 0.9) & (np.abs(py) <= 4.4)) | ((np.abs(px * 0.7 - (py - 2.0)) <= 0.8) & (np.abs(px + 1.2) <= 2.4))
    elif kind == 'skill':
        sg = (np.abs(px) <= 3) & (py >= -3.4) & (py <= 4.4 - np.abs(px) * 1.15)
    else:
        sg = (np.abs(px) ** 0.75 + np.abs(py) ** 0.75) <= 2.9
    sg &= i; c.put(dilate(sg) & i & ~sg, K['ink'], a * 0.6); c.put(sg, hi if false <= 0 else mid, a); c.put(sg & (px + py < 0), K['white'] if false <= 0 else hi, a); g.add(sg, {'attack': LW['crimson'], 'skill': LB, 'power': L['violet']}[kind], (0.5 + lit) * a * (1 - 0.6 * false)); g.add(m, LG['gold'], 0.4 * lit * a)
    if false > 0:                                                      # nor does the ink
        for k in range(3):
            qx = x + (k - 1) * 3.4 * s; ln = (2.5 + (k * 5 + 2) % 4 + 2.2 * math.sin((f / 24.0 + k * 0.37) * 2 * math.pi)) * s; l = (np.abs(c.x - qx) <= 0.6) & (c.y >= y + 6.5 * s) & (c.y <= y + 7.5 * s + ln); c.put(l, mid, false * a)
    return m


def dirk(c, g, x, y, ang, s=1.0, light=None):
    u, v = axes(c, x, y, ang); u, v = u / s, v / s; b = (u >= 0) & (u <= 13) & (np.abs(v) <= 2.0 * np.clip((13 - u) / 6.0, 0, 1)); gd = (np.abs(u + 0.6) <= 0.9) & (np.abs(v) <= 3.4); h = (u >= -6.5) & (u < -1) & (np.abs(v) <= 1.1); metal(c, g, b, v); c.put(outline_mask(gd | h) & ~b, K['ink']); c.put(h, K['violet2']); c.put(gd, GOLD[0]); g.add(b, light if light is not None else L['cyan'], 0.5)


# ---------------------------------------------------------------------------------------- La Falsificadora
def copia_barata_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); hit = 9; tb = c.rect(0, 52, AW - 1, 63); c.put(tb, hexc('#3a2218')); c.put(c.rect(0, 52, AW - 1, 52), hexc('#8a5636')); card(c, g, 22, 34, 'attack', 1.75, lit=0.5 + 0.5 * (f in (3, 4))); x = 62.0
    z = lerp(2, 33, max(0.0, min(1.0, (f - 5) / 4.0)) ** 2.2) if f < hit else 33.0 if f < hit + 3 else lerp(33, 2, ease_in_out(min(1.0, (f - hit - 2) / 7.0)))
    if 1 <= f <= 6:                                                    # it reads the good one
        u = (f - 1) / 5.0; sc = np.abs(c.y - lerp(20, 48, u)) < 0.8; m = sc & (np.abs(c.x - 22) < 11); c.put(m, CYA[0]); g.add(dilate(m), L['cyan'], 1.0); beam(c, g, 33, lerp(20, 48, u), x - 10, z - 4, CYA, L['cyan'], 0.5)
    if f >= hit:
        a = f - hit; al = 1.0 if f < 22 else 1 - (f - 21) / 3.0; card(c, g, x + (0.6 if a < 2 else 0), 35, 'attack', 1.7, ang=0.09, false=1.0, lit=0.1, f=f, a=al)
    st = (np.abs(c.x - x) <= 11.5) & (c.y > z - 6) & (c.y <= z); nk = (np.abs(c.x - x) <= 3.2) & (c.y > z - 20) & (c.y <= z - 6); kn = np.hypot((c.x - x) / 1.25, c.y - z + 21) <= 5; m = st | nk | kn
    if f < hit + 1 or z < 30:
        c.put(outline_mask(m), K['ink']); c.put(nk | kn, hexc('#7a4a30')); c.put((nk | kn) & (c.x < x - 1), hexc('#b9774a')); c.put(st, K['violet2']); c.put(st & (c.y < z - 4), K['violet4']); c.put(st & (c.y > z - 1), KW['crim4']); g.add(st & (c.y > z - 1), LW['crimson'], 0.8)
    burst(c, g, f, hit, x, 36, (K['white'], KW['crim5'], K['violet3']), L['violet'], 7701, arm=20, count=22, reach=22)
    for i in range(5):                                                 # ink everywhere
        a = f - hit
        if 0 <= a < 6:
            an = -2.6 + i * 0.52; px, py = x + math.cos(an) * a * 4.2, 38 + math.sin(an) * a * 3.6 + 0.5 * a * a; m = c.disc(px, py, 1.7 - a * 0.15); c.put(m, KW['crim3'])
    if f == hit:
        shake(c, g, 0, 1)
    finish(c, g, t, 7702, K['violet3'], GOLD[0], L['violet']); return c, g


def gemelas_sospechosas_frame(f):
    t = f / FRAMES; c, g = blank(); mirror_hall(c, g, t); fx, fy = 72.0, 30.0; hits = (6, 12, 18); foe_sigil(c, g, fx, fy, t, r=10.0, hit=last_hit(f, hits)); n = 1 + sum(f >= h - 4 for h in hits) if f < 22 else 1 + max(0, 3 - (f - 21) * 1)
    spots = ((15, 20), (32, 24), (15, 45), (32, 48)); order = (0, 1, 2, 3)
    for k in range(4):
        sx, sy = spots[k]
        if k < n:
            a = f - (hits[k - 1] - 4) if k else 9; s = 1.12 * (1.0 if a > 2 else 0.6 + 0.16 * a); card(c, g, sx, sy + math.sin((t + k * 0.25) * 2 * math.pi) * 0.8, 'attack', s, ang=(-0.08, 0.08, 0.06, -0.06)[k], w=1.0 if a > 3 or k == 0 else abs(math.cos(a * 0.9 + 0.4)), false=0.0 if k == 0 else 1.0, lit=0.8 if 0 <= a < 4 else 0.2, f=f + k * 5)
        else:
            o = (np.abs(c.x - sx) <= 6.7) & (np.abs(c.y - sy) <= 9.6); e = o & ~erode(o); c.put(e & (((c.x + c.y + f) % 4) < 2), K['violet3'], 0.55)
    for k, h in enumerate(hits):                                       # one more dagger each time
        for j in range(k + 1):
            a = f - h + 3; sx, sy = spots[j if j else 0]
            if 0 <= a < 3:
                u = (a + 1) / 3.0; an = math.atan2(fy - sy, fx - sx); dirk(c, g, lerp(sx + 6, fx - 9, u), lerp(sy, fy, u), an, 0.95); beam(c, g, lerp(sx + 6, fx - 9, max(0, u - 0.3)), lerp(sy, fy, max(0, u - 0.3)), lerp(sx + 6, fx - 9, u), lerp(sy, fy, u), CYA, L['cyan'], 0.6)
        burst(c, g, f, h, fx - 2, fy, (K['white'], CYA[0], KW['crim4']), LW['crimson'], 7711 + k, arm=14 + 6 * k, count=14 + 6 * k, reach=14 + 6 * k)
    if f == hits[2]:
        shake(c, g, 2, 0)
    finish(c, g, t, 7715, K['violet3'], CYA[0], L['violet']); return c, g


def firma_falsa_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); x, y = 38.0, 31.0; card(c, g, x, y, 'skill', 2.75, ang=-0.05, false=1.0, lit=0.1, f=f); k = min(1.0, max(0.0, (f - 2) / 9.0)) if f < 22 else 1 - (f - 21) / 3.0; pts = []
    for i in range(46):                                                # a signature nobody should believe
        u = i / 45.0; pts.append((lerp(18, 58, u), 46 + 4.6 * math.sin(u * 15) * (1 - u * 0.6) - 3 * u))
    n = int(k * 45)
    sg = np.zeros((AH, AW), bool)
    for i in range(n):
        sg |= c.line(*pts[i], *pts[i + 1])
    c.put(dilate(sg), K['ink']); c.put(sg | shift(sg, 0, 1), GOLD[0]); g.add(dilate(sg), LG['gold'], 0.9)
    q = pts[n] if f < 13 or f >= 22 else (lerp(pts[45][0], 72, min(1.0, (f - 12) / 3.0)), lerp(pts[45][1], 52, min(1.0, (f - 12) / 3.0))); quill(c, g, q[0], q[1], -0.95 + (0.1 if f % 2 else 0), VIO, 1.0)
    ox, oy = 17.0, 12.0; gone = f >= 13; o = np.hypot(c.x - ox, c.y - oy) <= 8.5; c.put(outline_mask(o), K['ink']); c.put(o, GOLD[2]); c.put(o & (c.x + c.y < ox + oy), GOLD[1]); i = np.hypot(c.x - ox, c.y - oy) <= 6.6; c.put(i, hexc('#16305e') if not gone else hexc('#123c34')); d = digits(c, '0' if 13 <= f < 23 else '2' if f < 10 or f >= 23 else '1', ox, oy, 2); c.put(d, K['white'] if gone else BLUE[0]); g.add(d, LG['gold'] if gone else LB, 1.0 if gone else 0.5)
    burst(c, g, f, 13, ox, oy, GOLD, LG['gold'], 7721, arm=17, count=18, reach=18); burst(c, g, f, 10, ox, oy, BLUE, LB, 7722, arm=9, count=8, reach=10); flash_star(c, g, f, 12, 58, 41, 11, GOLD, LG['gold'], 1.3)
    if 13 <= f <= 18:
        mana_drop(c, g, ox + 10 + (f - 13) * 3.4, oy - 2 - math.sin((f - 13) / 5.0 * math.pi) * 5, 1.2)
    finish(c, g, t, 7723, GOLD[0], K['violet3'], LG['gold']); return c, g


def obra_maestra_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); x, y = 44.0, 27.0
    for s in (-1, 0, 1):                                               # the easel
        l = c.line(x + s * 3, 4, x + s * 15, 62); d = dilate(l); c.put(dilate(d) & ~d, K['ink']); c.put(d, WOODY[1]); c.put(l, WOODY[0])
    bar = c.rect(28, 48, 60, 50); c.put(outline_mask(bar), K['ink']); c.put(bar, WOODY[1]); c.put(c.rect(28, 48, 60, 48), WOODY[0])
    card(c, g, x, y, 'power', 2.35, lit=0.7 + 0.3 * math.sin(t * 4 * math.pi)); fr = (np.abs(c.x - x) <= 17) & (np.abs(c.y - y) <= 22.5) & ~((np.abs(c.x - x) <= 14.4) & (np.abs(c.y - y) <= 20.2)); c.put(outline_mask(fr) & ~((np.abs(c.x - x) <= 13.5) & (np.abs(c.y - y) <= 19.5)), K['ink']); c.put(fr, GOLD[1]); c.put(fr & (c.x + c.y < x + y - 6), GOLD[0]); c.put(fr & (c.x + c.y > x + y + 18), GOLD[2]); g.add(fr, LG['gold'], 0.45)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m = np.abs(c.x - x - sx * 15.6) + np.abs(c.y - y - sy * 21.2) <= 3; c.put(outline_mask(m), K['ink']); c.put(m, GOLD[0])
    for i, (sx, sy, kind) in enumerate(((11, 19, 'attack'), (77, 19, 'skill'), (11, 46, 'skill'), (77, 46, 'attack'))):
        h = 4 + i * 4; a = f - h; done = a >= 0 and f < 22 + (i > 1) * 0; bob = math.sin((t + i * 0.2) * 2 * math.pi)
        if -2 <= a < 3 or (22 <= f <= 23):
            w = abs(math.cos((a + 2) / 4.0 * math.pi)) if f < 22 else abs(math.cos((f - 21) / 2.0 * math.pi * 0.5 + 0.3))
        else:
            w = 1.0
        card(c, g, sx, sy + bob, 'power' if done else kind, 1.1, ang=(-0.12, 0.12, 0.1, -0.1)[i], w=w, false=1.0 if done else 0.0, lit=0.9 if 0 <= a < 3 else 0.2, f=f + i * 4)
        if -3 <= a < 1:                                                # one brushstroke each
            u = (a + 4) / 4.0; s = -1 if sx < x else 1; beam(c, g, x + s * 15, y, lerp(x + s * 15, sx, u), lerp(y, sy, u), VIO, L['violet'], 0.9, 2)
        burst(c, g, f, h, sx, sy, VIO, L['violet'], 7731 + i, arm=13, count=12, reach=14)
    finish(c, g, t, 7735, GOLD[0], K['violet3'], LG['gold']); return c, g


WOODY = (hexc('#c98a55'), hexc('#8a5636'), hexc('#4a2c20'))


# ---------------------------------------------------------------------------------------- La Bestia
def beast_eye(c, g, x, y, w, open_, look=0.0, slit=1.0, gain=1.0):
    h = w * 0.62 * open_; u = (c.x - x) / w; lid = np.clip(1 - u * u, 0, None) ** 0.8 * h; m = (np.abs(u) <= 1) & (np.abs(c.y - y) <= lid); rim = (np.abs(u) <= 1.14) & (np.abs(c.y - y) <= np.clip(1.3 - u * u, 0, None) ** 0.8 * (h + 2.2)); c.put(dilate(rim), K['ink']); c.put(rim, FUR[1]); c.put(rim & (c.y < y - h * 0.6), FUR[0], 0.9)
    if open_ < 0.06:
        c.put((np.abs(c.y - y) < 0.7) & (np.abs(u) < 0.95), KW['crim2']); return
    ix = x + look * w * 0.32; q = np.hypot((c.x - ix), (c.y - y)); c.put(m, hexc('#7a1020')); c.put(m & (q <= w * 0.66), hexc('#c02a24')); c.put(m & (q <= w * 0.52), hexc('#ff5a3a')); c.put(m & (q <= w * 0.32), hexc('#ffc04a')); st = m & (np.abs(c.x - ix) <= (0.6 + w * 0.09 * slit) * np.clip(1 - ((c.y - y) / (w * 0.6)) ** 2, 0, 1)); c.put(st, K['ink']); hl = np.hypot(c.x - ix + w * 0.2, c.y - y + w * 0.2) <= max(0.9, w * 0.08); c.put(hl & m, K['white']); th = np.arctan2(c.y - y, c.x - ix); c.put(m & (q > w * 0.36) & (q < w * 0.62) & (((th * 4.2) % 1) < 0.25), hexc('#8a1820')); g.add(m & ~st, LW['crimson'], 0.75 * gain); g.add(m & (q <= w * 0.52) & ~st, LG['gold'], 0.4 * gain); g.add(rim & ~m, LW['crimson'], 0.18 * gain)


def garra_de_la_bestia_frame(f):
    t = f / FRAMES; c, g = blank(); night_forest(c, g, t); hit = 9; u = 0.0 if f < 5 else ((f - 4) / 5.0) ** 1.4 if f <= hit else 1.0 if f < 13 else 1 - ease_in_out((f - 12) / 11.0); px, py = lerp(66, 45, u) + (1 if f < 5 and f % 2 else 0), lerp(6, 39, u)
    for i in range(2):                                                 # what is behind it
        ex, ey = 74 + i * 9, 13; op = 0.0 if f in (18, 19) else 1.0; m = (((c.x - ex) / 3.2) ** 2 + ((c.y - ey - (i * 2 - 1) * (c.x - ex) * 0.2) / 1.6) ** 2) <= 1; c.put(m, hexc('#ff5a3a'), op); c.put(m & (np.abs(c.x - ex) < 0.7), GOLD[0], op); g.add(m, LW['crimson'], 1.0 * op)
    if f >= hit - 1:                                                   # three cuts that stay open
        a = f - hit; al = 1.0 if a < 6 else max(0.0, 1 - (a - 5) / 7.0)
        for i in range(3):
            n = 20
            for j in range(n):
                w = j / (n - 1.0)
                if w <= (a + 2) / 2.5:
                    qx, qy = lerp(62, 14, w) + i * 11 - 6 + math.sin(w * math.pi) * -4, lerp(12, 60, w) + i * 1.5; m = c.disc(qx, qy, (2.7 - max(0, a) * 0.12) * math.sin((w * 0.94 + 0.03) * math.pi)); c.put(dilate(m), KW['crim1'], al * 0.7); c.put(m, KW['crim4'] if a > 1 else K['white'], al); c.put(c.disc(qx, qy, 0.8), KW['crim5'], al); g.add(m, LW['crimson'], al)
    arm = np.zeros((AH, AW), bool)
    for i in range(14):
        w = i / 13.0; arm |= c.disc(lerp(px + 4, 96, w), lerp(py - 6, -8 + py * 0.1, w), lerp(10.5, 15, w))
    arm |= c.disc(px, py, 11.5); fz = arm | (dilate(arm) & (((c.x * 3 + c.y * 5).astype(int) % 7) < 3)); c.put(outline_mask(fz), K['ink']); c.put(fz, FUR[2]); c.put(arm, FUR[1]); c.put(arm & (((c.x * 2 - c.y * 3).astype(int) % 11) < 2), FUR[0]); c.put(arm & ~shift(arm, 1, -1) & (c.x < px + 12), FUR[0])
    for i in range(4):                                                 # toes and claws
        an = 2.95 - i * 0.52; tx, ty = px + math.cos(an) * 10.5, py + math.sin(an) * 9.5; toe = c.disc(tx, ty, 4.6); c.put(outline_mask(toe), K['ink']); c.put(toe, FUR[1]); c.put(toe & (c.y < ty - 1), FUR[0]); an2 = an + 0.22; cl = c.poly([(tx + math.cos(an2 + 1.2) * 2.8, ty + math.sin(an2 + 1.2) * 2.8), (tx + math.cos(an2 - 1.2) * 2.8, ty + math.sin(an2 - 1.2) * 2.8), (tx + math.cos(an2 - 0.15) * 12, ty + math.sin(an2 - 0.15) * 12)]); c.put(outline_mask(cl), K['ink']); c.put(cl, IVORY[1]); c.put(cl & (c.x < tx + math.cos(an2) * 5), IVORY[0]); g.add(cl, LG['gold'], 0.25)
    burst(c, g, f, hit, 34, 42, CRIM, LW['crimson'], 7741, arm=22, count=24, reach=26)
    if f == hit:
        shake(c, g, -2, 1)
    finish(c, g, t, 7742, KW['crim4'], K['violet3'], LW['crimson']); return c, g


def colmillo_de_la_bestia_frame(f):
    t = f / FRAMES; c, g = blank(); night_forest(c, g, t); hit = 9; op = 1.0 if f < 6 else 1 - ((f - 5) / 4.0) ** 1.6 if f <= hit else 0.0 if f < 15 else ease_in_out((f - 14) / 9.0); gap = 2.0 + 19.0 * op; x, y = 48.0, 32.0; jaw = math.sin(t * 4 * math.pi) * 0.6 if op > 0.9 else 0; foe_sigil(c, g, x, y, t, r=9.0, hit=f - hit if f >= hit else -99) if op > 0.25 or f < hit else None; throat = (np.abs(c.x - x) <= 30) & (np.abs(c.y - y) <= gap)
    g.add(throat, LW['crimson'], 0.08)
    for s in (-1, 1):                                                  # two jaws, and nothing else to be seen
        yy = y + s * (gap + jaw); cur = ((c.x - x) / 34.0) ** 2 * 7.0; m = (s * (c.y - yy) + cur >= 2.5) & (s * (c.y - yy) + cur <= 24) & (np.abs(c.x - x) <= 38 - 0.3 * np.abs(c.y - yy)); fz = m | (dilate(m) & (((c.x * 5 + c.y * 3).astype(int) % 7) < 3)); c.put(outline_mask(fz), K['ink']); c.put(fz, FUR[2]); c.put(m, FUR[1]); c.put(m & (((c.x * 2 + c.y * 3 * s).astype(int) % 11) < 2), FUR[0]); gum = m & (s * (c.y - yy) + cur <= 6); c.put(gum, hexc('#7a1c30')); c.put(gum & (s * (c.y - yy) + cur <= 3.6), hexc('#b03a4a'))
        for i in range(-4, 5):
            tx = x + i * 7.0 + (0 if s < 0 else 3.4); ln = (15 if abs(i) == 2 and s < 0 or i in (-2, 1) and s > 0 else 7.5) - abs(i) * 0.4; by = yy + s * (3.2 - ((tx - x) / 34.0) ** 2 * 7.0)
            if abs(tx - x) < 33:
                th = c.poly([(tx - 2.9, by + s * 2), (tx + 2.9, by + s * 2), (tx + 0.4, by - s * ln)]); c.put(outline_mask(th), K['ink']); c.put(th, IVORY[1]); c.put(th & (c.x < tx - 0.4), IVORY[0]); c.put(th & (c.x > tx + 1.6), IVORY[2]); g.add(th, LG['gold'], 0.12)
    for i in range(2):
        m = (((c.x - x + 17 - i * 34) / 4.6) ** 2 + ((c.y - 6 + 0.35 * (1 - 2 * i) * -(c.x - x + 17 - i * 34) + op * 3) / 2.2) ** 2) <= 1; c.put(m, hexc('#ff5a3a')); c.put(m & (np.abs(c.x - x + 17 - i * 34) < 0.8), GOLD[0]); g.add(m, LW['crimson'], 1.0)
    burst(c, g, f, hit, x, y, CRIM, LW['crimson'], 7751, arm=30, count=30, reach=30)
    for i in range(4):                                                 # what it takes goes to her
        a = f - hit - 1 - i
        if 0 <= a < 5:
            u = (a + 1) / 5.0; m = c.disc(lerp(x, 10, u), lerp(y, 54, u) - math.sin(u * math.pi) * 9, 2.0); c.put(outline_mask(m), K['ink']); c.put(m, KW['crim5']); g.add(m, LW['crimson'], 1.0)
    life_heart(c, g, 10, 54, s=0.95, fill=0.55 if f < 15 else 0.85 if f < 22 else 0.7, green=1.0 if 15 <= f < 20 else 0.0, beat=1.0 if f in (15, 16) else 0.2); flash_star(c, g, f, 15, 10, 54, 11, (K['white'], hexc('#a8f0a0'), hexc('#58c850')), np.array([0.4, 1.0, 0.4, 1]), 1.2)
    if f == hit:
        shake(c, g, 0, 1)
    finish(c, g, t, 7752, KW['crim4'], K['violet3'], LW['crimson']); return c, g


def cola_de_la_bestia_frame(f):
    t = f / FRAMES; c, g = blank(); night_badlands(c, g, t); hit = 10; sw = 0.0 if f < 5 else ease_in_out((f - 4) / 6.0) if f <= hit else 1.0 if f < 17 else 1 - ease_in_out((f - 16) / 8.0); wv = math.sin(t * 2 * math.pi) * (1 - sw) * 2.5; n = 26; bx, by = 84.0, 62.0; pts = []
    for i in range(n):                                                 # low and lazy, then up and across
        u = i / (n - 1.0); a0 = (bx - u * 66, by - 9 - 12 * math.sin(u * 2.7) + wv * u + 6 * u); a1 = (bx - 58 * u ** 0.8 + 20 * max(0.0, u - 0.62), by - 8 - 47 * math.sin(min(1.0, u * 1.03) * 1.85)); pts.append((lerp(a0[0], a1[0], sw), lerp(a0[1], a1[1], sw)))
    for i in range(n):
        u = i / (n - 1.0); x, y = pts[i]; r = lerp(12.0, 3.2, u ** 0.85); x2, y2 = pts[min(n - 1, i + 1)] if i < n - 1 else (2 * x - pts[i - 1][0], 2 * y - pts[i - 1][1]); an = math.atan2(y2 - y, x2 - x); m = c.disc(x, y, r); c.put(outline_mask(m), K['ink']); c.put(m, FUR[2]); c.put(np.hypot(c.x - x - math.sin(an) * r * 0.25, c.y - y + math.cos(an) * r * 0.25) <= r * 0.72, FUR[1])
        if i % 3 == 1:                                                 # plates and thorns on the outer side
            ox, oy = x - math.sin(an) * r * 0.85, y + math.cos(an) * r * 0.85; p = c.poly([(ox - math.cos(an) * 3.6, oy - math.sin(an) * 3.6), (ox + math.cos(an) * 3.6, oy + math.sin(an) * 3.6), (ox - math.sin(an) * (4 + r * 0.55) + math.cos(an) * 2, oy + math.cos(an) * (4 + r * 0.55) + math.sin(an) * 2)]); c.put(outline_mask(p), K['ink']); c.put(p, IVORY[1]); c.put(p & (c.y < oy - 1), IVORY[0]); c.put(p & (c.y > oy + 1), IVORY[2])
        if i % 3 == 2:
            q = m & (np.abs((c.x - x) * math.cos(an) + (c.y - y) * math.sin(an)) < 0.8); c.put(q, KW['crim2']); g.add(q, LW['crimson'], 0.35)
    ex, ey = pts[-1]; an = math.atan2(ey - pts[-3][1], ex - pts[-3][0]); sp = c.poly([(ex + math.cos(an + 1.9) * 7, ey + math.sin(an + 1.9) * 7), (ex + math.cos(an) * 14, ey + math.sin(an) * 14), (ex + math.cos(an - 1.9) * 7, ey + math.sin(an - 1.9) * 7), (ex, ey)]); c.put(outline_mask(sp), K['ink']); c.put(sp, IVORY[1]); c.put(sp & (c.y < ey), IVORY[0]); g.add(sp, LG['gold'], 0.3)
    if f >= hit - 1:                                                   # and it stands as a wall
        a = f - hit; fade = max(0.0, 1 - max(0, a) / 12.0); ward_n(c, g, 24, 33, 15 + min(4, max(0, a)) * 1.5, a=fade)
        for i in range(3):
            b = a - i * 3
            if -2 <= b < 0:
                u = (b + 3) / 3.0; l = c.line(lerp(-14, 12, u), 24 + i * 9, lerp(-14, 12, u) - 10, 20 + i * 9); c.put(dilate(l) & ~l, K['ink']); c.put(l, KW['crim4']); g.add(l, LW['crimson'], 0.8)
            burst(c, g, f, hit + i * 3, 13, 24 + i * 9, BLUE, LB, 7761 + i, arm=13, count=12, reach=12)
    if f == hit:
        smoke(c, f, hit, 28, 58, count=4, life=5, seed=7764)
    finish(c, g, t, 7765, BLUE[0], K['violet3'], LB); return c, g


def ojo_de_la_bestia_frame(f):
    t = f / FRAMES; c, g = blank(); dark_wood(c, g, t); op = 0.0 if f < 2 else ease_out(min(1.0, (f - 1) / 3.0)) if f < 21 else 1 - ease_in_out((f - 20) / 4.0); x, y = 44.0, 24.0; look = 0.0 if f < 6 else -0.9 * ease_in_out(min(1.0, (f - 5) / 2.0)) if f < 12 else -0.9 + 1.8 * ease_in_out(min(1.0, (f - 11) / 3.0)) if f < 19 else 0.9 * (1 - (f - 18) / 3.0)
    fur = (((c.x - x) / 42.0) ** 2 + ((c.y - y) / 25.0) ** 2) <= 1; fz = fur | (dilate(fur) & (((c.x * 5 + c.y * 3).astype(int) % 7) < 3)); c.put(fz, FUR[2], 0.92); c.put(fur & (((c.x * 2 + np.abs(c.y - y) * 3).astype(int) % 13) < 2), FUR[1]); beast_eye(c, g, x, y, 23.0, op, look, slit=1.0 if f < 6 else 0.5, gain=1.0 + 0.3 * (f in (7, 14)))
    for i, (sx, h) in enumerate(((16, 8), (72, 15))):                  # what it looks at has no price
        a = f - h + 5; u = 0.0 if a < 0 else ease_out(min(1.0, a / 4.0)); z = lerp(78, 47, u) if f < 21 else lerp(47, 78, (f - 20) / 4.0); b = f - h; card(c, g, sx, z, 'attack', 1.25, ang=(-0.1, 0.1)[i], lit=0.8 if b >= 0 else 0.1); ox, oy = sx - 7, z - 9; o = np.hypot(c.x - ox, c.y - oy) <= 5; c.put(outline_mask(o), K['ink']); c.put(o, hexc('#16305e') if b < 0 else hexc('#7a1020')); d = digits(c, '0' if b >= 0 else '2', ox, oy, 1); c.put(d, K['white']); g.add(d, LW['crimson'] if b >= 0 else LB, 0.9)
        if 0 <= b < 4 and f < 21:
            cone = c.poly([(x + look * 7, y), (sx - 9, z - 6), (sx + 9, z - 6)]); g.add(cone, LW['crimson'], 0.4 * (1 - b / 5.0)); c.put(cone & (((c.x + c.y * 2 + f) % 5) < 1), hexc('#ff5a3a'), 0.5 * (1 - b / 5.0))
        burst(c, g, f, h, ox, oy, (K['white'], GOLD[0], hexc('#ff5a3a')), LW['crimson'], 7771 + i, arm=14, count=14, reach=13)
    finish(c, g, t, 7775, KW['crim4'], GOLD[0], LW['crimson'], dark=0.8); return c, g


def corazon_de_la_bestia_frame(f):
    t = f / FRAMES; c, g = blank(); drip_cave(c, g, t); beats = (2, 6, 14, 18); age = last_hit(f, beats); b = max(0.0, 1 - age / 3.0) if age >= 0 else 0.0; x, y = 34.0, 32.0; s = 2.45 * (1 + 0.12 * b); dx, dy = (c.x - x) / s, (c.y - y) / s; g.add(np.hypot(c.x - x, c.y - y) < 27, LW['crimson'], 0.10 + 0.22 * b)
    body = (np.hypot((dx + 1.6) / 4.9, (dy + 0.8) / 5.2) <= 1) | (np.hypot((dx - 2.6) / 3.8, (dy + 1.6) / 4.2) <= 1) | ((dy >= 0) & (np.abs(dx + dy * 0.12) <= 5.6 - dy * 0.92) & (dy <= 6.4)); tubes = ((np.abs(dx + 1.8) <= 1.5) & (dy < -3) & (dy > -9)) | ((np.abs(dx - 2.6 - (dy + 5) * -0.35) <= 1.2) & (dy < -4) & (dy > -8.4)); m = body | tubes; c.put(outline_mask(m), K['ink']); c.put(tubes, hexc('#5a1628')); c.put(tubes & (dy < -7.4), hexc('#2a0a14')); c.put(body, hexc('#4a1022')); c.put(body & (dx + dy < 0.4), hexc('#7a1a30')); c.put(body & (np.hypot(dx + 3, dy + 3) < 1.4), hexc('#c04a58'))
    for (x0, y0, x1, y1) in ((-1, -5, 0.5, 5.5), (-0.4, -1.5, 4, 1.5), (-0.2, 0.6, -4.4, 2.0), (0.2, 2.6, 2.6, 3.4)):                # veins that light up with it
        l = c.line(x + x0 * s, y + y0 * s, x + x1 * s, y + y1 * s) & body; c.put(l, hexc('#ff5a3a') if b > 0.3 else KW['crim3']); g.add(dilate(l), LW['crimson'], 0.4 + 1.2 * b)
    for i in range(3):                                                 # the ribs it hangs in
        for sd in (-1, 1):
            r = np.abs(np.hypot((c.x - x) / 24.0, (c.y - y + 13 - i * 13) / 7.5) - 1) < 0.17; rb = r & (sd * (c.x - x) > 5.5 + i) & (c.y > y - 16 + i * 13); c.put(outline_mask(rb), K['ink']); c.put(rb, IVORY[1]); c.put(rb & (c.x < x), IVORY[0]); c.put(rb & ((c.y - y + 13 - i * 13) > 5), IVORY[2])
    for i, h in enumerate(beats):
        a = f - h
        if 0 <= a <= 6:
            ring(c, g, x, y, 12 + a * 4.6, KW['crim4'], LW['crimson'], 0.75 * (1 - a / 7.0), 0.8)
            u = min(1.0, (a + 1) / 5.0); px, py = lerp(x + 16, 72, u), lerp(y, 32, u) - math.sin(u * math.pi) * 8; m2 = c.disc(px, py, 2.4); (c.put(outline_mask(m2), K['ink']), c.put(m2, KW['crim5']), g.add(m2, LW['crimson'], 1.0)) if a < 5 else None
    fill = 0.15 + 0.2 * sum(f >= h + 4 for h in beats) if f < 22 else 0.95 - 0.4 * (f - 21); life_heart(c, g, 73, 32, s=1.35, fill=fill, green=1.0 if any(4 <= f - h <= 6 for h in beats) else 0.0, beat=1.0 if any(f - h == 4 for h in beats) else 0.2)
    for i, h in enumerate(beats):
        flash_star(c, g, f, h + 4, 73, 32, 13, (K['white'], hexc('#a8f0a0'), hexc('#58c850')), np.array([0.4, 1.0, 0.4, 1]), 1.0)
    finish(c, g, t, 7785, KW['crim4'], hexc('#a8f0a0'), LW['crimson'], dark=0.8); return c, g


# ---------------------------------------------------------------------------------------- El Acaparador
def todo_sirve_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); x, y = 44.0, 32.0; n = min(6, f // 2 + 1) if f < 20 else max(0, 6 - (f - 19) * 2); m0 = (np.abs(c.x - x) <= 20) & (c.y >= y - 24) & (c.y <= y + 27 - np.clip(np.abs(c.x - x) - 2, 0, 99) ** 1.25 * 0.52); o = m0 & ~erode(m0); c.put(o & (((c.x + c.y + f) % 4) < 2), K['violet3'], 0.7)
    parts = (('wood', (x - 21, y - 25, x - 6, y + 1)), ('iron', (x - 6, y - 25, x + 8, y - 8)), ('card', (x + 8, y - 25, x + 21, y - 2)), ('pot', (x - 6, y - 8, x + 12, y + 10)), ('cloth', (x - 21, y + 1, x + 2, y + 28)), ('card2', (x + 2, y + 6, x + 21, y + 28)))
    for i, (k, (x0, y0, x1, y1)) in enumerate(parts):                  # a plank, a grate, a card, a pot lid, a rag
        if i >= n:
            continue
        a = f - i * 2; oy = -4 + 2 * a if a < 2 else 0; r = c.rect(int(x0), int(y0), int(x1) - 1, int(y1) - 1) & m0; r = np.roll(r, oy, 0) if oy else r; c.put(r, K['ink']); q = erode(r)
        if k == 'wood':
            c.put(q, hexc('#8a5636')); c.put(q & ((c.x.astype(int) % 5) == 0), hexc('#4a2c20')); c.put(q & ((c.x.astype(int) % 5) == 1), hexc('#b9774a'))
        elif k == 'iron':
            c.put(q, SILVER[2]); c.put(q & (((c.x.astype(int) % 4) == 0) | ((c.y.astype(int) % 5) == 0)), hexc('#4d5877')); c.put(q & (c.x + c.y < x0 + y0 + 9), SILVER[1])
        elif k == 'card':
            c.put(q, GOLD[1]); c.put(erode(q), hexc('#5a1020')); sg = np.abs((c.x - x0) - (y1 - c.y) * 0.62) < 1.2; c.put(erode(q) & sg, KW['crim5'])
        elif k == 'pot':
            c.put(q, hexc('#b06a3a')); d = np.hypot(c.x - (x0 + x1) / 2, c.y - (y0 + y1) / 2); c.put(q & (d < 7), hexc('#d8925a')); c.put(q & (d < 5), hexc('#b06a3a')); c.put(q & (d < 2.4), GOLD[0])
        elif k == 'cloth':
            c.put(q, KW['crim2']); c.put(q & (((c.x + c.y).astype(int) % 8) < 4), KW['crim3']); c.put(q & (((c.x - c.y).astype(int) % 8) == 0), GOLD[1])
        else:
            c.put(q, GOLD[1]); c.put(erode(q), hexc('#16305e')); c.put(erode(q) & (np.abs(c.x - (x0 + 8)) + np.abs(c.y - (y0 + 7)) < 5), BLUE[0])
        for (nx, ny) in ((x0 + 3, y0 + 3), (x1 - 3, y0 + 3)):
            nl = c.disc(nx, ny, 1.0) & r; c.put(nl, K['white'])
        burst(c, g, f, i * 2 + 2, (x0 + x1) / 2, (y0 + y1) / 2, WARM, LG['gold'], 7791 + i, arm=9, count=8, reach=10)
    if 13 <= f < 20:                                                   # and it holds
        a = f - 13; e = dilate(m0) & ~m0; c.put(e, BLUE[0]); g.add(dilate(e), LB, 1.0 - a * 0.1); ward_n(c, g, x, y, 25 + min(5, a * 2), a=max(0.0, 0.9 - a / 8.0))
    burst(c, g, f, 13, x, y, BLUE, LB, 7797, arm=24, count=24, reach=30, gravity=0.0); finish(c, g, t, 7798, GOLD[0], BLUE[0], LG['gold']); return c, g


def torre_de_cartas_frame(f):
    t = f / FRAMES; c, g = blank(); card_table(c, g, t); base = 58.0; fall = 14; hit = 18; fx, fy = 73.0, 48.0; foe_sigil(c, g, fx, fy, t, r=9.0, hit=f - hit if f >= hit else -99); pieces = []
    for lv in range(4):                                                # tents of two cards with a flat one over them
        for k in range(4 - lv):
            cx = 30 + (k - (3 - lv) / 2.0) * 13; by = base - lv * 13.5; pieces += [(cx - 3.2, by - 6, 0.30, lv), (cx + 3.2, by - 6, -0.30, lv)]
            if k < 3 - lv:
                pieces.append((cx + 6.5, by - 12.6, math.pi / 2, lv))
    order = sorted(range(len(pieces)), key=lambda i: (pieces[i][3], pieces[i][0])); N = len(order); lean = 0.0 if f < 11 else 0.05 * math.sin(f * 2.6) if f < fall else 0
    for r, i in enumerate(order):
        x, y, an, lv = pieces[i]; b = r * 9.0 / N
        if f < b:
            continue
        kind = ('attack', 'skill', 'power')[i % 3]; col = TYPES[kind]
        if f >= fall:                                                  # and over it goes
            a = f - fall + 1; u = min(1.0, a / 4.0); tx, ty = fx + ((i * 7) % 17 - 8) * 1.1, fy + ((i * 5) % 13 - 6); h = math.sin(u * math.pi) * (4 + lv * 5); x, y = lerp(x, tx, u ** 1.3), lerp(y, ty, u ** 1.3) - h; an = an + u * (2 + i % 4); al = 1.0 if f < 20 else max(0.0, 1 - (f - 19) / 4.0)
        else:
            x += (base - y) * lean; al = 1.0
        co, si = math.cos(an), math.sin(an); dx, dy = c.x - x, c.y - y; lx, ly = dx * co + dy * si, -dx * si + dy * co; m = (np.abs(lx) <= 1.3 if f < fall else np.abs(lx) <= 3.6) & (np.abs(ly) <= 6.4 if f < fall else np.abs(ly) <= 5.2); c.put(outline_mask(m), K['ink'], al); c.put(m, GOLD[0] if f < fall else GOLD[1], al); e = m & (np.abs(ly) <= 5.2 if f < fall else np.abs(ly) <= 4) & (np.abs(lx) <= 0.8 if f < fall else np.abs(lx) <= 2.4); c.put(e, col[1], al); c.put(e & (ly < 0), col[2], al); g.add(m, LG['gold'], 0.15 * al)
    flash_star(c, g, f, 10, 30, 6, 13, GOLD, LG['gold'], 1.3); burst(c, g, f, hit, fx, fy, CRIM, LW['crimson'], 7801, arm=28, count=30, reach=28); burst(c, g, f, hit, fx, fy, GOLD, LG['gold'], 7802, arm=14, count=20, reach=34)
    if hit <= f <= hit + 1:
        shake(c, g, 0, 2 if f == hit else -1)
    finish(c, g, t, 7803, GOLD[0], KW['crim4'], LG['gold']); return c, g


def acaparar_frame(f):
    t = f / FRAMES; c, g = blank(); cellar(c, g, t); hits = (6, 9, 12); x, y = 44.0, 50.0; fat = 1.0 + 0.09 * sum(f >= h for h in hits) if f < 21 else 1.27 - 0.09 * (f - 20); sq = 0.10 if any(f - h in (0, 1) for h in hits) else 0.0; w, h0 = 15 * fat * (1 + sq), 13 * fat * (1 - sq)
    for i, (sx, kind) in enumerate(((18, 'attack'), (44, 'power'), (70, 'skill'))):
        h = hits[(1, 0, 2)[i]]; a = f - h + 4
        if f >= 20:
            u = (f - 19) / 5.0; card(c, g, sx, 15 + math.sin((t + i * 0.3) * 2 * math.pi), kind, 1.35, a=u, lit=0.4)
        elif a < 0:
            card(c, g, sx, 15 + math.sin((t + i * 0.3) * 2 * math.pi), kind, 1.35, lit=0.4)
        elif a < 4:                                                    # not one: all
            u = (a + 1) / 4.0; card(c, g, lerp(sx, x, u), lerp(15, 36, u) - math.sin(u * math.pi) * 6, kind, 1.35 - 0.6 * u, ang=(1 if sx < x else -1) * u * 1.4 if sx != x else u * 0.8, lit=0.8)
        for k in range(5):                                             # the light it stood on
            l = c.pixel(sx + (k - 2) * 3, 30); c.put(l, GOLD[1], 0.7 if a < 0 or f >= 20 else 0.2)
    body = (((c.x - x) / w) ** 2 + ((c.y - y - 1) / h0) ** 2) <= 1; nk = (np.abs(c.x - x) <= 7 + np.abs(c.y - (y - h0 - 1)) * 0.9) & (c.y >= y - h0 - 5) & (c.y <= y - h0 + 4); m = body | nk; c.put(outline_mask(m), K['ink']); c.put(m, hexc('#7a5230')); c.put(m & (c.x + c.y * 0.6 < x + y * 0.6 - 5), hexc('#b07c48')); c.put(m & (c.x > x + w * 0.5), hexc('#553722')); hole = (((c.x - x) / (9.5 * (1 + sq))) ** 2 + ((c.y - y + h0 + 4) / 2.2) ** 2) <= 1; c.put(hole, K['ink']); g.add(hole, LG['gold'], 0.9 if 4 <= f < 14 else 0.2); rope = m & (np.abs(c.y - (y - h0 + 1.5)) < 1.1); c.put(rope, GOLD[0]); p = body & (np.abs(c.x - x - 4) <= 5) & (np.abs(c.y - y - 3) <= 4.5); c.put(p, KW['crim2']); c.put(p & ~erode(p) & (((c.x + c.y).astype(int) % 2) == 0), GOLD[0])
    if f >= 13 and f < 21:                                             # corners that no longer fit
        for i, (dx, dy, an, kind) in enumerate(((-11, -15, -0.5, 'attack'), (1, -20, 0.1, 'power'), (11, -15, 0.55, 'skill'))):
            card(c, g, x + dx, y + dy - 5, kind, 0.95, ang=an, lit=0.4, keep=c.y < y - h0 - 2)
    for i, h in enumerate(hits):
        burst(c, g, f, h, x, y - h0 - 4, GOLD, LG['gold'], 7811 + i, arm=13 + 3 * i, count=12, reach=14 + 3 * i)
    finish(c, g, t, 7815, GOLD[0], K['violet3'], LG['gold']); return c, g


def biblioteca_infinita_frame(f):
    t = f / FRAMES; c, g = blank(); c.put(np.ones((AH, AW), bool), hexc('#140e22')); vx, vy = 44.0, 28.0; rng = np.random.default_rng(7821); cols = [KW['crim2'], KW['crim3'], hexc('#1d4fa8'), hexc('#2f6cae'), hexc('#5b34a0'), hexc('#8a4fd0'), hexc('#3c7a3a'), hexc('#b07c2c'), hexc('#7a4a30')]
    side = np.sign(c.x - vx); d = np.abs(c.x - vx) + 0.5; z = 44.0 / d; row = (c.y - vy) / d                                                # a corridor of shelves in perspective
    for sd in (-1, 1):
        s = (side == sd) & (d > 5); r = np.floor(row * 3.4 + 100); fr = (row * 3.4 + 100) % 1; u = z * 2.2 + t * 4; bk = np.floor(u * 3.0); fb = (u * 3.0) % 1; idx = ((bk % 12) * 7 + (r % 9) * 13 + (3 if sd > 0 else 0)).astype(int) % 9; shade = np.clip((d - 4) / 32.0, 0, 1); inside = s & (np.abs(row) < 1.05)
        for k in range(9):
            c.put(inside & (idx == k) & (fr > 0.12 + 0.05 * k), cols[k], shade)
        c.put(inside & (fb < 0.2 / np.clip(d / 10.0, 0.6, 3)), K['ink'], 0.9); c.put(inside & (fr <= 0.12), hexc('#a8683e'), shade); c.put(inside & (fr <= 0.05), hexc('#d8925a'), shade); c.put(inside & (np.abs(fr - 0.55) < 0.06) & ((idx % 3) == 0), GOLD[0], shade); c.put(s & ((u % 4) < 0.35) & (np.abs(row) < 1.1), hexc('#6b4128'), shade)
    fl = row > 1.05; c.put(fl, hexc('#2a1c30')); c.put(fl & (((44.0 / d * 0 + 34.0 / np.clip(c.y - vy, 1, 99) * 3 + t * 4) % 1) < 0.22), hexc('#4a3350')); cp = fl & (np.abs(c.x - vx) < (c.y - vy) * 0.42); c.put(cp, KW['crim2']); c.put(cp & (np.abs(np.abs(c.x - vx) - (c.y - vy) * 0.38) < 0.8), GOLD[1]); lt = np.hypot(c.x - vx, c.y - vy); c.put(lt < 5.5, GOLD[0]); c.put(lt < 3.2, K['white']); g.add(lt < 12, LG['gold'], np.clip(1 - lt / 12, 0, 1) * 1.2)
    for i in range(5):                                                 # they come out on their own
        q = ((f + i * 24 / 5.0) % 24) / 24.0; sd = -1 if i % 2 else 1; k = q ** 1.6; sx = vx + sd * (5 + 30 * k) * (1 - 0.35 * max(0.0, q - 0.6)); sy = vy - 4 + math.sin(q * 5 + i) * 6 * k + 8 * k; card(c, g, sx, sy, ('attack', 'skill', 'power')[i % 3], 0.25 + 1.35 * k, ang=sd * 0.25 * math.sin(q * 6), w=abs(math.cos(q * 5 + i)) * 0.75 + 0.25, lit=0.7, a=1.0 if q < 0.88 else (1 - q) / 0.12)
    finish(c, g, t, 7825, GOLD[0], K['violet3'], LG['gold'], dark=0.9); return c, g


# ---------------------------------------------------------------------------------------- support
def nudo_en_el_panuelo_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); x, y = 44.0, 35.0; k = 0.0 if f < 3 else ease_in_out((f - 2) / 5.0) if f < 7 else 1.0 if f < 15 else 1 - ease_in_out((f - 14) / 5.0) if f < 19 else 0.0; k = max(0.0, min(1.0, k)); cost = '2' if f < 15 else '1' if f < 23 else '2'; tug = math.sin(f * 2.2) * 0.8 if 8 <= f < 13 else 0
    cl = (hexc('#f6ecf6'), hexc('#d3bfe2'), hexc('#8f78b0'))
    if k < 0.98:
        z = y - 2 - (10 * math.sin(min(1.0, (f - 15) / 6.0) * math.pi) if 15 <= f < 21 else 0); s0 = 1.6 * (1 - 0.35 * k); half = lerp(27, 13, k); hh = lerp(9, 13, k); lay = c.poly([(x - half, y + 13 - k * 3), (x, y + 13 + hh * 0.75), (x + half, y + 13 - k * 3), (x, y + 13 - hh * 0.75 - k * 3)]); c.put(outline_mask(lay), K['ink']); c.put(lay, cl[1]); c.put(lay & (c.x + c.y < x + y + 13), cl[0]); bd = lay & ~erode(erode(lay)); c.put(bd, KW['crim4']); c.put(lay & ((((c.x + c.y).astype(int)) % 7) == 0) & (((c.x - c.y).astype(int) % 7) == 0), KW['crim4']); card(c, g, x, z, 'power', s0, lit=0.5 + 0.5 * (15 <= f < 20)); ox, oy = x - 10 * s0 / 1.6, z - 12 * s0 / 1.6; o = np.hypot(c.x - ox, c.y - oy) <= 5; c.put(outline_mask(o), K['ink']); c.put(o, hexc('#16305e')); d = digits(c, cost, ox, oy, 1); c.put(d, K['white']); g.add(o, LB, 0.4 + (0.8 if 15 <= f < 20 else 0))
        for sx, sy in ((-1, -0.3), (1, -0.3), (-0.4, 1), (0.4, 1)):    # four corners that climb
            if k > 0.05:
                px, py = x + sx * half, y + 13 + sy * 6; qx, qy = lerp(px, x, k), lerp(py, y - 12, k); p = c.poly([(px - 4 * (1 - k) - 1, py), (px + 4 * (1 - k) + 1, py), (qx, qy)]); c.put(outline_mask(p), K['ink']); c.put(p, cl[1])
    else:
        by = y + 7; b = (((c.x - x) / 17.0) ** 2 + ((c.y - by - 2) / 14.0) ** 2) <= 1; c.put(outline_mask(b), K['ink']); c.put(b, cl[1]); c.put(b & (c.x + c.y < x + by - 3), cl[0]); c.put(b & (c.x + c.y > x + by + 14), cl[2])
        for i in range(5):
            f1 = c.line(x + (i - 2) * 2, by - 11, x + (i - 2) * 6.6, by + 9); c.put(f1 & b, cl[2], 0.8)
        dots = b & ((((c.x - x) * 1.0 + 100).astype(int) % 6) == 0) & ((((c.y - by) + 100).astype(int) % 6) == 0); c.put(dilate(dots) & b, KW['crim4']); gl = (np.abs(c.x - x) < 6) & (np.abs(c.y - by - 2) < 8); g.add(gl, L['violet'], 0.35 + 0.25 * math.sin(f))
        for sd in (-1, 1):                                             # and the knot, pulled tight
            e = c.poly([(x, by - 12), (x + sd * (13 + tug), by - 25), (x + sd * (19 + tug), by - 15)]); c.put(outline_mask(e), K['ink']); c.put(e, cl[1]); c.put(e & (c.y < by - 17), cl[0]); c.put(e & ~erode(e) & (np.abs(c.x - x) > 11), KW['crim4'])
        kn = (((c.x - x) / 5.2) ** 2 + ((c.y - by + 12) / 3.8) ** 2) <= 1; c.put(outline_mask(kn), K['ink']); c.put(kn, cl[0]); c.put(kn & (c.x > x + 1), cl[2])
    burst(c, g, f, 8, x, y - 5, VIO, L['violet'], 7831, arm=17, count=14, reach=20); burst(c, g, f, 15, x, y - 4, GOLD, LG['gold'], 7832, arm=22, count=22, reach=26); finish(c, g, t, 7833, K['violet3'], GOLD[0], L['violet']); return c, g


def brujula_vieja_frame(f):
    t = f / FRAMES; c, g = blank(); sea_cliff(c, g, t); x, y = 44.0, 33.0; stop = 13; spots = ((14, 17), (74, 17), (14, 47), (74, 47)); pick = 1; tgt = math.atan2(spots[pick][1] - y, spots[pick][0] - x); ang = tgt - (1 - ease_out(min(1.0, f / 13.0))) * 4 * math.pi if f < stop else tgt + (0.25, -0.16, 0.08, -0.04, 0, 0, 0, 0, 0, 0, 0)[f - stop]
    for i, (sx, sy) in enumerate(spots):
        me = i == pick and f >= stop; a = f - stop; hot = f < stop and math.cos(ang - math.atan2(sy - y, sx - x)) > 0.8
        if me and f < 22:
            w = abs(math.cos(min(1.0, a / 4.0) * math.pi)); z = -3 * math.sin(min(1.0, a / 5.0) * math.pi)
            if a >= 2:
                card(c, g, sx, sy + z, 'attack', 1.35, w=max(0.15, w), lit=0.9)
            else:
                paint_card(c, g, sx, sy + z, max(0.15, w), size=1.75, glow=0.9)
        else:
            paint_card(c, g, sx, sy + math.sin((t + i * 0.25) * 2 * math.pi) * 0.7 - (1 if hot else 0), 1.0, size=1.6, glow=0.9 if hot else 0.15, alpha=1.0 if f < stop or f >= 22 else 0.6)
    q = np.hypot(c.x - x, c.y - y); d = q <= 17.5; lp = np.abs(np.hypot(c.x - x, c.y - y + 21) - 4) < 1.1; c.put(outline_mask(lp), K['ink']); c.put(lp, GOLD[1]); c.put(outline_mask(d), K['ink']); c.put(d, GOLD[2]); c.put(d & (c.x + c.y < x + y - 6), GOLD[1]); c.put(d & (q > 16.4) & (c.x + c.y < x + y), GOLD[0]); i = q <= 14; c.put(i, K['ink']); i = q <= 13.2; c.put(i, SHEET[1]); c.put(i & (c.x + c.y < x + y - 2), SHEET[0]); cr = c.line(x - 9, y - 9, x - 2, y - 3) | c.line(x - 2, y - 3, x - 5, y + 3); c.put(cr, SHEET[3], 0.7)
    for k in range(8):
        a = k * math.pi / 4; c.put(c.line(x + math.cos(a) * (10 if k % 2 == 0 else 11.5), y + math.sin(a) * (10 if k % 2 == 0 else 11.5), x + math.cos(a) * 12.6, y + math.sin(a) * 12.6), K['ink'] if k % 2 == 0 else SHEET[3])
    ux, uy = math.cos(ang), math.sin(ang)
    for s, col, hi in ((1, KW['crim3'], KW['crim5']), (-1, hexc('#4d5877'), hexc('#98a2c0'))):
        n = c.poly([(x - uy * 2.6, y + ux * 2.6), (x + uy * 2.6, y - ux * 2.6), (x + s * ux * 11.5, y + s * uy * 11.5)]); c.put(outline_mask(n) & i, K['ink']); c.put(n, col); c.put(c.line(x, y, x + s * ux * 10, y + s * uy * 10), hi); g.add(n, LW['crimson'], 0.7 if s > 0 else 0.0)
    c.put(c.disc(x, y, 1.9), GOLD[0])
    if f >= stop and f < 21:
        beam(c, g, x + ux * 15, y + uy * 15, spots[pick][0] - 9, spots[pick][1] + 5, (K['white'], KW['crim5'], KW['crim3']), LW['crimson'], 0.8 * (1 - (f - stop) / 9.0))
    burst(c, g, f, stop + 2, *spots[pick], GOLD, LG['gold'], 7841, arm=18, count=18, reach=18); finish(c, g, t, 7842, GOLD[0], KW['crim4'], LG['gold']); return c, g


def revolver_la_ceniza_frame(f):
    t = f / FRAMES; c, g = blank(); cellar(c, g, t); x, base = 44.0, 58.0; stir = math.sin(f * 1.15) if f < 11 else 0.0; h = 13 + (1 if f < 11 and f % 2 else 0); ash = (c.y <= base + 4) & (c.y >= base - h * np.clip(1 - ((c.x - x) / 33.0) ** 2, 0, 1) - 0.8 * np.sin(c.x * 0.9 + stir)); c.put(outline_mask(ash), K['ink']); c.put(ash, hexc('#4a4656')); c.put(ash & (c.y < base - h * np.clip(1 - ((c.x - x) / 33.0) ** 2, 0, 1) + 2.5), hexc('#8d889c')); rng = np.random.default_rng(7851)
    for i in range(34):                                                # embers under it
        ex, ey = x + rng.uniform(-28, 28), base - rng.uniform(-3, 9); on = ash & c.disc(ex, ey, 0.9); k = 0.5 + 0.5 * math.sin(t * 4 * math.pi + i); c.put(on, KG['fire3'] if k > 0.5 else KG['fire1']); g.add(on, LG['gold'], 0.9 * k)
    up = f - 10; al = 1.0 if f < 21 else 1 - (f - 20) / 4.0
    if up >= 0:                                                        # it puts itself back together
        u = ease_out(min(1.0, up / 7.0)); z = lerp(base - 6, 24, u); made = min(1.0, up / 7.0); c2, g2 = blank(); card(c2, g2, x, z, 'power', 1.9, ang=0.06 * math.sin(t * 4 * math.pi), lit=0.8); m = c2.px[..., 3] > 0.5; line = z + 17 - 36 * made; whole = m & (c.y > line + 2 * np.sin(c.x * 1.1)) & (c.B < al); c.px[whole] = c2.px[whole]; g.px[whole, :3] += g2.px[whole, :3]; e = m & (np.abs(c.y - line - 2 * np.sin(c.x * 1.1)) < 1.4) & (made < 1); c.put(e, KG['fire5']); g.add(dilate(e), LG['gold'], 1.3)
        for i in range(16):                                            # flakes going back to it
            q = ((up * 1.7 + i * 1.3) % 8) / 8.0; sx = x + math.cos(i * 2.4) * 26 * (1 - q); sy = lerp(base - 4, line, q); m2 = c.disc(sx, sy, 1.2 - 0.4 * q); (c.put(m2, hexc('#8d889c') if q < 0.6 else KG['fire4']), g.add(m2, LG['gold'], q)) if made < 1 else None
    pk = 1.0 if f < 10 else max(0.0, 1 - (f - 9) / 4.0) if f < 20 else (f - 19) / 5.0
    if pk > 0.02:                                                      # the poker
        tx, ty = x + 17 * stir, base - 5; bx, by = tx + 22 + stir * 4, ty - 46; oy = -(1 - pk) * 50; l = c.line(tx, ty + oy, bx, by + oy); m = dilate(l) & ~ash | (dilate(l) & (c.y < ty + oy - 5)); c.put(dilate(m) & ~m, K['ink']); c.put(m, hexc('#6a7086')); c.put(l & m, SILVER[1]); hd = c.disc(bx, by + oy, 3.0); c.put(outline_mask(hd), K['ink']); c.put(hd, GOLD[1])
        if f < 11 and f % 3 == 0:
            sparks(c, g, f, f, tx, ty, 7853 + f, 8, (0.8, 2.2), 5, WARM, LG['gold'], gravity=0.05)
    for b in (1, 4, 7):
        sparks(c, g, f, b, x + 15 * math.sin(b * 1.15), base - 7, 7860 + b, 9, (0.9, 2.4), 6, WARM, LG['gold'], gravity=0.08, spread=(math.pi * 1.1, math.pi * 1.9)); smoke(c, f, b, x + 12 * math.sin(b), base - 14, count=2, life=7, seed=7870 + b, cols=(hexc('#5a566a'), hexc('#8d889c')))
    burst(c, g, f, 17, x, 24, (K['white'], KG['fire5'], KG['fire3']), LG['gold'], 7858, arm=24, count=24, reach=26, gravity=0.0); finish(c, g, t, 7859, KG['fire4'], K['violet3'], LG['gold']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v)}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
