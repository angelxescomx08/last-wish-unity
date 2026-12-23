"""Animated pixel-art illustrations for the neutral one-of-a-kind cards (Domain UniqueContent; 88x64, 24 frames at 12 fps,
seamless loop). See unique_art.py for the shared bits and docs/art-style.md for the vocabulary.
  ultimo_cartucho      Último Cartucho (solo si es tu última carta): the last cartridge drops into a flintlock on the wall walk;
                       the hammer falls and a single shot goes through a sigil.
  talisman_cosido      Talismán Cosido (en la mano, +3 a tus Ataques): a stitched charm hangs still and beats; with each beat a red
                       thread lights and the swords round it burn brighter.
  semilla_dormida      Semilla Dormida (5 combates y florece): a seed under the earth lights five rings one by one, sprouts and
                       opens into a golden flower.
  golpe_justo          Golpe Justo (en 0 exacto recuperas tu maná): one precise thrust empties a life bar to the very last pixel and
                       the mana crystals light up again.
  dado_del_destino     Dado del Destino (1d6 decide): a bone die tumbles across the table, stops on six and its three prizes jump out.
  tregua               Tregua (nadie golpea): two swords stand crossed in the snow under a white flag and the eye of the sigil closes.
  comodin              Comodín (copia de tu última carta): a jester's cap bobs over one card that keeps changing its face.
  herencia_maldita     Herencia Maldita (+2 de maná y una Herida para siempre): a family chest gives two mana crystals and,
                       after them, a gashed card with a black breath.
  carta_de_despedida   Carta de Despedida (si mueres, tu próxima partida empieza con tu última carta): a letter folds itself round a
                       card, takes a wax seal and flies away over the sea.
  turno_robado         Turno Robado (otro turno; luego ellos actúan dos veces): an hourglass turns over before its time, and the sand
                       it owes lights a sigil twice.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, star4, outline_mask
from mage_art import sparks, ellipse_ring
from warrior_art import shake
from rogue_pool_art import KR, mana_drop, speed_lines
from rogue_pool_art_2 import paint_card
from rogue_pool_art_4 import die_in_air
from rogue_pool_art_5 import type_card, war_table, jester_cap, theatre, attic_room
from rogue_pool_art_6 import hp_bar
from warrior_pool_art import foe_sigil, sword, KW, LW
from warrior_pool_art_2 import rampart_night, sanctum_hill
from warrior_pool_art_3 import standing_stones, order_hall
from warrior_pool_art_4 import snowfall, snowy_pass, ward_n
from mage_pool_art import KG, LG, lerp, smoke, sea_cliff
from synergy_art import gashed_card
from unique_art import blank, finish, flash_star, CRIM, BLUE, LB
from unique_art_3 import blade_glyph

CYA = (K['cyan4'], K['cyan3'], K['cyan1'])
VIO = (K['violet4'], K['violet3'], K['violet1'])
GLD = (KG['gold3'], KG['gold2'], KG['gold1'])
PAPER = (hexc('#8f7a58'), hexc('#c9b28a'), hexc('#efe2c4'))


# ---------------------------------------------------------------------------------------- Último Cartucho
UC_LOAD, UC_COCK, UC_FIRE = 5, 8, 13
UC_FOE = (75.0, 29.0)


def flintlock(c, g, x, y, kick, cock, glow):
    """A flintlock pistol pointing right: walnut stock, brass, a long steel barrel; kick 0..1 throws the muzzle up."""
    a = -0.30 * kick - 0.10
    co, si = math.cos(a), math.sin(a)
    x -= 5 * kick
    lx, ly = (c.x - x) * co + (c.y - y) * si, -(c.x - x) * si + (c.y - y) * co
    barrel = (lx >= -6) & (lx <= 27) & (np.abs(ly + 3.4) <= 2.0)
    ring = (np.abs(lx - 26) <= 1.2) & (np.abs(ly + 3.4) <= 2.8)
    stock = (lx >= -12) & (lx <= 20) & (ly >= -1.8) & (ly <= np.where(lx < 4, 3.0, 1.6))
    grip = (np.abs((lx + 12) + (ly - 2) * 0.55) <= 3.4) & (ly >= -2.5) & (ly <= 14)
    pommel = (lx + 19.5) ** 2 + (ly - 14) ** 2 <= 11
    lock = (lx >= -8) & (lx <= 2) & (np.abs(ly + 0.4) <= 1.6)
    ha = -1.9 if cock else -0.75
    hx, hy = -6 + math.cos(ha) * 6, -3 + math.sin(ha) * 6
    n = np.clip(((lx + 6) * (hx + 6) + (ly + 3) * (hy + 3)) / 36.0, 0, 1)
    hammer = np.hypot(lx + 6 - n * (hx + 6), ly + 3 - n * (hy + 3)) <= 1.2
    hammer |= np.hypot(lx - hx, ly - hy) <= 1.7
    guard = (np.abs(np.hypot((lx + 3.5) / 1.3, ly - 3.2) - 3.4) <= 0.65) & (ly > 2.4)
    whole = barrel | ring | stock | grip | pommel | lock | hammer | guard
    c.put(dilate(whole) & ~whole, K['ink'])
    wood = stock | grip
    c.put(guard, KG['gold1'])
    c.put(wood, hexc('#6b3f26')); c.put(wood & ~shift(wood, 1, 1), hexc('#9a6440')); c.put(wood & ~shift(wood, -1, -1), hexc('#42251a'))
    c.put(barrel, hexc('#8e99b8')); c.put(barrel & (ly < -4.2), hexc('#dfe6f6')); c.put(barrel & (ly > -2.6), hexc('#4d5674'))
    c.put(ring | pommel | lock, KG['gold1']); c.put((ring | pommel | lock) & (ly < np.where(pommel, 13.5, -0.4)), KG['gold2']); c.put(pommel & (lx < -20) & (ly < 13), KG['gold3'])
    c.put(hammer, hexc('#c9d2e6')); c.put(hammer & (lx < hx), hexc('#8e99b8'))
    run = barrel & ((np.floor(lx) % 7) < 3) & (np.abs(ly + 3.4) < 0.8) & (lx > 0); c.put(run, KG['fire3'] if glow > 0.5 else K['cyan2'], min(1.0, 0.25 + glow)); g.add(run, LG['fire'] if glow > 0.5 else L['cyan'], glow)

    def at(u, v):
        return x + u * co - v * si, y + u * si + v * co
    return at


def ultimo_cartucho_frame(f):
    t = f / FRAMES
    c, g = blank()
    rampart_night(c, g, t)
    sx, sy = UC_FOE
    age = f - UC_FIRE
    kick = 0.0 if age < 0 else (1.0, 0.85, 0.6, 0.35, 0.15, 0.05)[age] if age < 6 else 0.0
    cock = UC_COCK <= f < UC_FIRE
    glow = 0.0 if f < UC_LOAD + 1 or f > UC_FIRE + 1 else (f - UC_LOAD) / 8.0
    foe_sigil(c, g, sx, sy, t, r=8.5, hit=age if 0 <= age <= 9 else -99)
    at = flintlock(c, g, 30.0, 42.0, kick, cock, glow)
    mx, my = at(29, -3.4)
    if f < UC_LOAD or f >= 21:                                        # the only one left
        k = 1.0 if f < UC_LOAD else (f - 20) / 4.0
        u = 0.0 if f < 2 or f >= 21 else ((f - 1) / (UC_LOAD - 1.0)) ** 1.6
        bx, by = lerp(24, 27, u), lerp(16, 36, u) + (math.sin(t * 4 * math.pi) * 0.8 if u == 0 else 0)
        shell = (np.abs(c.x - bx) <= 2) & (np.abs(c.y - by) <= 4.5) & ~((np.abs(c.x - bx) > 1) & (c.y < by - 3.4))
        c.put(outline_mask(shell), K['ink'], k); c.put(shell, KG['gold2'], k); c.put(shell & (c.x < bx), KG['gold3'], k); c.put(shell & (c.y < by - 1.5), KW['crim4'], k); c.put(shell & (np.abs(c.y - by - 3.2) < 0.6), KG['gold1'], k)
        g.add(shell, LG['gold'], 0.6 * k)
        ring = ellipse_ring(c, bx, by, 8, 8, 0.6) & (((c.x + c.y + f) % 4) < 2); c.put(ring, KG['gold2'], 0.7 * k * (1 - u)); g.add(ring, LG['gold'], 0.5 * k * (1 - u))
    flash_star(c, g, f, UC_LOAD, 27, 37, 8, GLD, LG['gold'])
    flash_star(c, g, f, UC_COCK, *at(-9, -9), 5, (K['white'], hexc('#c9d2e6')), L['white'])
    if 0 <= age <= 2:                                                 # fire
        an = math.atan2(sy - my, sx - mx)
        for i in range(7):
            th = an + (i - 3) * 0.27; ln = (16, 11, 6)[age] * (1.0 if i == 3 else 0.72 if i % 2 else 0.45)
            tip = c.poly([(mx - math.sin(th) * 2.4, my + math.cos(th) * 2.4), (mx + math.cos(th) * ln, my + math.sin(th) * ln), (mx + math.sin(th) * 2.4, my - math.cos(th) * 2.4)])
            c.put(tip, KG['fire3']); g.add(tip, LG['fire'], 0.9)
        core = c.disc(mx + 2, my, (5, 3.4, 2)[age]); c.put(core, K['white']); g.add(core, LG['fire'], 1.0)
        ln = c.line(mx, my, sx, sy); c.put(dilate(ln), KG['fire3'], (0.9, 0.5, 0.2)[age]); c.put(ln, K['white'], (1.0, 0.8, 0.4)[age]); g.add(ln, LG['fire'], 1.4 - 0.4 * age)
    smoke(c, f, UC_FIRE + 1, mx, my, count=6, life=8, seed=5303, spread=5, cols=(KG['smoke2'], KG['smoke3']))
    if 0 <= age <= 5:                                                 # out of the other side
        ring = ellipse_ring(c, sx, sy, 6 + age * 4, 6 + age * 4, 1.2 - age * 0.15); c.put(ring, KG['fire3'], 1 - age / 6.0); g.add(ring, LG['fire'], 1 - age / 6.0)
        if age >= 1:
            hole = c.disc(sx, sy, 2.2); c.put(hole, K['ink'])
    flash_star(c, g, f, UC_FIRE, sx, sy, 17, (KG['fire5'], KG['fire3']), LG['fire'], 1.8)
    sparks(c, g, f, UC_FIRE, sx, sy, 5301, 20, (1.1, 3.0), 7, (KG['fire5'], KG['fire3'], KW['crim4']), LG['fire'], gravity=0.12)
    finish(c, g, t, 5305, KG['gold3'], K['violet3'], LG['gold'])
    if age == 0:
        shake(c, g, -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Talismán Cosido
def talisman_cosido_frame(f):
    t = f / FRAMES
    c, g = blank()
    attic_room(c, g, t)
    x, y = 44.0, 33.0
    a = f % 12                                                        # two heartbeats
    beat = (0.35, 1.0, 0.75, 0.5, 0.3, 0.15, 0.05)[a] if a < 7 else 0.0
    sway = math.sin(t * 2 * math.pi) * 0.10
    px, py = 44.0, -6.0
    cx, cy = px + math.sin(sway) * (y - py), py + math.cos(sway) * (y - py)
    cord = c.line(px, py, cx, cy - 14); c.put(dilate(cord), K['ink']); c.put(cord, KG['gold1'])
    for i, (bx, by, an) in enumerate(((13.0, 47.0, -1.05), (75.0, 47.0, -math.pi + 1.05))):      # the Ataques it feeds
        glow = beat if a < 7 else 0.0
        ux, uy = math.cos(an), math.sin(an)
        lab = sword(c, g, bx, by, an, t, s=0.62, fury=0.5 + 0.5 * beat, rune_gain=1.0 + beat)
        edge = dilate(lab > 0) & ~(lab > 0); c.put(edge, KW['crim4'], 0.25 + 0.75 * glow); g.add(edge, LW['crimson'], 0.3 + 1.0 * glow)
        # the red thread that joins them
        for j in range(22):
            u = j / 21.0
            tx, ty = lerp(cx + (-9 if i == 0 else 9), bx + ux * 9, u), lerp(cy + 3, by + uy * 9, u) + math.sin(u * math.pi) * 6
            m = c.pixel(tx, ty); c.put(dilate(m) & ~m, K['ink'], 0.5); c.put(m, KW['crim4'])
            run = max(0.0, 1 - abs(u - a / 4.0) * 4) if a <= 5 else 0.0
            if run > 0:
                c.put(c.disc(tx, ty, 1.1), KW['crim5'] if run < 0.7 else K['white'], run); g.add(c.disc(tx, ty, 1.4), LW['crimson'], run)
        flash_star(c, g, a, 4, bx + ux * 14, by + uy * 14, 8, CRIM, LW['crimson'], 1.3)
        for k in range(3):                                            # +3
            aa = a - 4 - k
            if 0 <= aa <= 4:
                m = c.rect(int(bx + (k - 1) * 5) - 1, int(by - 6 - aa * 2), int(bx + (k - 1) * 5) + 1, int(by - 6 - aa * 2)) | c.rect(int(bx + (k - 1) * 5), int(by - 7 - aa * 2), int(bx + (k - 1) * 5), int(by - 5 - aa * 2))
                c.put(dilate(m) & ~m, K['ink'], 1 - aa / 5.0); c.put(m, KW['crim5'], 1 - aa / 5.0); g.add(m, LW['crimson'], 1 - aa / 5.0)
    # the charm: a heart of two cloths sewn by hand, a button and a bone
    s = 1.0 + 0.10 * beat
    co, si = math.cos(sway), math.sin(sway)
    lx, ly = ((c.x - cx) * co - (c.y - cy) * si) / s, ((c.x - cx) * si + (c.y - cy) * co) / s
    body = ((np.abs(lx) - 5.2) ** 2 + (ly + 4.5) ** 2 <= 46) | ((ly > -4) & (np.abs(lx) <= 11.6 - (ly + 4) * 0.72) & (ly < 12))
    c.put(dilate(body) & ~body, K['ink'])
    left, right = hexc('#7d2b3f'), hexc('#46527e')
    c.put(body & (lx < 0), left); c.put(body & (lx >= 0), right)
    c.put(body & (lx < 0) & (((np.floor(lx) + np.floor(ly)) % 4) == 0), hexc('#9c3c52')); c.put(body & (lx > 3) & (ly > 1) & (lx < 8) & (ly < 7), hexc('#7a6a4a'))
    c.put(body & ~shift(body, 1, 1), hexc('#c25e70')); c.put(body & ~shift(body, -1, -1), hexc('#2a2b48'))
    seam = body & (np.abs(lx) < 0.6); c.put(seam, K['ink'])
    st = body & (np.abs(lx) < 2.6) & ((np.round(ly) % 4) == 0); c.put(st, PAPER[2]); g.add(st, LW['crimson'], 1.4 * beat)
    rim = body & ~erode(erode(body)) & erode(body) & (((np.floor(lx * 1.3) + np.floor(ly)) % 3) != 0); c.put(rim, PAPER[1])
    but = (lx + 5.4) ** 2 + (ly + 4) ** 2 <= 7.5; c.put(dilate(but) & ~but, K['ink']); c.put(but, KG['gold2']); c.put(but & (lx < -5.6), KG['gold3']); c.put(but & (np.abs(np.abs(lx + 5.4) - 0.9) < 0.5) & (np.abs(ly + 4) < 0.6), K['ink'])
    cross = ((np.abs(lx - 5.4) < 0.7) & (np.abs(ly + 4.2) < 2.6)) | ((np.abs(ly + 4.2) < 0.7) & (np.abs(lx - 5.4) < 2.6)); c.put(cross, KW['crim5']); g.add(cross, LW['crimson'], 0.5 + beat)
    halo = dilate(dilate(body)) & ~dilate(body); g.add(halo, LW['crimson'], 1.1 * beat); c.put(halo, KW['crim4'], 0.7 * beat)
    if a <= 6:
        r = 16 + a * 4.0; ring = ellipse_ring(c, cx, cy, r, r * 0.9, 0.6); c.put(ring, KW['crim4'], 0.7 * (1 - a / 7.0)); g.add(ring, LW['crimson'], 0.7 * (1 - a / 7.0))
    finish(c, g, t, 5313, KW['crim4'], KG['gold3'], LW['crimson'])
    return c, g


# ---------------------------------------------------------------------------------------- Semilla Dormida
SD_RINGS, SD_BLOOM, SD_WILT = (0, 2, 4, 6, 8), 11, 20


def semilla_dormida_frame(f):
    t = f / FRAMES
    c, g = blank()
    sanctum_hill(c, g, t)
    x, ground = 44.0, 38.0
    earth = c.y >= ground + np.sin(c.x * 0.16) * 1.0
    c.put(earth, hexc('#2b1d20')); c.put(earth & (c.y > 47), hexc('#1e1418')); c.put(earth & (((c.x * 7 + c.y * 13) % 23) < 1), hexc('#47302c')); c.put(earth & (((c.x * 5 + c.y * 11) % 41) < 1), hexc('#6a4a3a'))
    grass = earth & ~shift(earth, 0, 1); c.put(grass, hexc('#3f8a52')); c.put(shift(grass, 0, -1) & (((c.x * 3) % 7) < 2), hexc('#5fb56a'))
    lit = sum(1 for b in SD_RINGS if f >= b) if f < SD_WILT else 5 if f < 22 else 5 - (f - 21) * 2
    grow = 0.0 if f < 7 else ease_out(min(1.0, (f - 6) / 5.0)) if f < SD_WILT else 1 - (f - SD_WILT + 1) / 4.0
    bloom = 0.0 if f < SD_BLOOM else ease_out(min(1.0, (f - SD_BLOOM + 1) / 4.0)) if f < SD_WILT else max(0.0, 1 - (f - SD_WILT + 1) / 3.0)
    sy = 51.0
    for i in range(5):                                                # one ring for every fight won with it
        on = i < lit
        rx = 6.0 + i * 5.6
        ring = ellipse_ring(c, x, sy, rx, rx * 0.42, 0.45) & earth & (((np.arctan2(c.y - sy, c.x - x) * (3 + i) + i + t * 2 * math.pi) % 2) < (1.35 if on else 0.8))
        c.put(ring, KG['gold1'] if on else hexc('#4a3530')); g.add(ring, LG['gold'], 0.28 if on else 0.0)
        if i < len(SD_RINGS):
            flash_star(c, g, f, SD_RINGS[i], x + rx, sy, 4, GLD, LG['gold'], 1.0)
    for i, (dx, ln) in enumerate(((-9, 9), (-4, 11), (5, 10), (10, 8))):     # roots
        k = max(0.25 if i in (1, 2) else 0.0, grow)
        m = c.line(x + dx * 0.15, sy + 3, x + dx * k, sy + 3 + ln * k); c.put(m & earth, hexc('#b98f62'))
    beat = max(0.0, math.sin(t * 6 * math.pi))
    seed = ((c.x - x) / (4.2 + 0.3 * beat)) ** 2 + ((c.y - sy) / (5.4 + 0.3 * beat)) ** 2 <= 1
    c.put(dilate(seed) & ~seed, K['ink']); c.put(seed, hexc('#a8692f')); c.put(seed & (c.x < x), hexc('#d99a4c')); c.put(seed & (np.abs(c.x - x + 1 + (c.y - sy) * 0.15) < 0.6), KG['gold3']); g.add(seed, LG['gold'], 0.06 + 0.03 * lit)
    if grow > 0.05:                                                   # it wakes
        ty = lerp(sy - 4, 17.0, grow)
        for j in range(26):
            u = j / 25.0
            py = lerp(sy - 4, ty, u); px = x + math.sin(u * 4.2) * 2.2 * u
            m = c.disc(px, py, 1.1); c.put(dilate(m) & ~m & ~seed, K['ink'], 0.8)
        for j in range(26):
            u = j / 25.0
            py = lerp(sy - 4, ty, u); px = x + math.sin(u * 4.2) * 2.2 * u
            m = c.disc(px, py, 1.1); c.put(m, hexc('#3f8a52')); c.put(c.pixel(px - 0.6, py), hexc('#8fe08a'))
        for side, at_ in ((-1, 0.62), (1, 0.75)):
            if grow > at_:
                k = (grow - at_) / (1 - at_)
                lx0, ly0 = x + math.sin(at_ * 4.2) * 2.2 * at_, lerp(sy - 4, ty, at_)
                leaf = c.poly([(lx0, ly0), (lx0 + side * 6 * k, ly0 - 5 * k), (lx0 + side * 12 * k, ly0 - 4 * k), (lx0 + side * 7 * k, ly0 + 1 * k)])
                c.put(outline_mask(leaf), K['ink']); c.put(leaf, hexc('#3f8a52')); c.put(leaf & (c.y < ly0 - 3 * k), hexc('#8fe08a'))
        hx, hy = x + math.sin(4.2) * 2.2, ty
        if bloom <= 0:
            bud = ((c.x - hx) / 2.4) ** 2 + ((c.y - hy) / 3.4) ** 2 <= 1; c.put(outline_mask(bud), K['ink']); c.put(bud, hexc('#5fb56a')); c.put(bud & (c.y < hy), KG['gold2'])
        else:
            for layer, (n, r, w, off, col, hi) in enumerate(((8, 12.5, 3.4, 0.0, KG['gold1'], KG['gold2']), (8, 9.0, 3.0, math.pi / 8, KG['gold2'], KG['gold3']))):
                for i in range(n):
                    th = i / n * 2 * math.pi + off
                    r_ = r * bloom
                    pet = c.poly([(hx + math.cos(th) * 1.5, hy + math.sin(th) * 1.5), (hx + math.cos(th - 0.32) * r_ * 0.65, hy + math.sin(th - 0.32) * r_ * 0.6), (hx + math.cos(th) * r_, hy + math.sin(th) * r_ * 0.92), (hx + math.cos(th + 0.32) * r_ * 0.65, hy + math.sin(th + 0.32) * r_ * 0.6)])
                    c.put(outline_mask(pet), K['ink'] if layer == 0 else hexc('#8a4f1c')); c.put(pet, col); c.put(pet & (c.y < hy) & (c.x < hx + 3), hi); g.add(pet, LG['gold'], 0.05)
            core = c.disc(hx, hy, 3.4 * bloom); c.put(outline_mask(core), hexc('#8a4f1c')); c.put(core, hexc('#d06a2a')); c.put(core & (((c.x + c.y) % 2) < 1), KG['gold3']); g.add(core, LG['gold'], 0.3 * bloom)
            for i in range(12):                                       # rays and pollen
                th = i / 12.0 * 2 * math.pi + t * math.pi / 3
                r0 = 16.0 + (i % 2) * 3
                m = c.line(hx + math.cos(th) * r0, hy + math.sin(th) * r0, hx + math.cos(th) * (r0 + 3), hy + math.sin(th) * (r0 + 3)) & ~earth
                c.put(m, KG['gold3'], 0.8 * bloom); g.add(m, LG['gold'], 0.8 * bloom)
    flash_star(c, g, f, SD_BLOOM + 1, x - 2, 17, 17, GLD, LG['gold'], 1.7)
    sparks(c, g, f, SD_BLOOM + 1, x - 2, 17, 5321, 18, (0.8, 2.2), 7, GLD, LG['gold'], gravity=0.04)
    finish(c, g, t, 5323, KG['gold3'], hexc('#8fe08a'), LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Golpe Justo
GJ_AIM, GJ_HIT, GJ_BACK = 5, 9, 12


def golpe_justo_frame(f):
    t = f / FRAMES
    c, g = blank()
    order_hall(c, g, t)
    sx, sy = 66.0, 25.0
    age = f - GJ_HIT
    dead = 1 <= age < 12
    if not dead:
        foe_sigil(c, g, sx, sy, t, r=9.0, hit=age if age == 0 else -99, a=1.0 if f <= GJ_HIT else (f - 20) / 4.0)
    elif age <= 7:                                                    # nothing left over: it goes out like a lamp
        ring = ellipse_ring(c, sx, sy, 9 - age, 9 - age, 0.7); c.put(ring, K['white'] if age < 3 else KW['crim4'], 1 - age / 8.0); g.add(ring, LW['crimson'], 1 - age / 8.0)
    left = 0.24 if f < GJ_HIT else 0.0 if f < 20 else 0.24 * (f - 19) / 4.0
    hp_bar(c, g, sx, sy + 16, 26, left, flash=1.0 if age == 0 else 0.0)
    if f < GJ_HIT:                                                    # the cut is measured beforehand
        k = min(1.0, (f + 1) / 3.0)
        x0 = int(sx - 13); w = int(26 * 0.24)
        br = c.rect(x0, int(sy) + 20, x0 + w, int(sy) + 20) | c.rect(x0, int(sy) + 19, x0, int(sy) + 20) | c.rect(x0 + w, int(sy) + 19, x0 + w, int(sy) + 20); c.put(br, KG['gold3'], k); g.add(br, LG['gold'], 0.8 * k)
    if 1 <= age <= 8:                                                 # a clean zero
        z = c.rect(int(sx) - 2, int(sy) + 20, int(sx) + 2, int(sy) + 27) & ~c.rect(int(sx) - 1, int(sy) + 21, int(sx) + 1, int(sy) + 26)
        k = 1.0 if age < 6 else 1 - (age - 5) / 4.0
        c.put(dilate(z) & ~z, K['ink'], k); c.put(z, KG['gold3'], k); g.add(z, LG['gold'], 0.9 * k)
    aim = math.atan2(sy - 41, sx - 24)
    if f < GJ_AIM:
        d = -math.sin(t * 2 * math.pi) * 0.8
    elif f < GJ_HIT:
        d = -4.0 * (f - GJ_AIM + 1) / 4.0
    elif f <= GJ_HIT + 1:
        d = 13.0
    else:
        d = 13.0 * (1 - ease_in_out(min(1.0, (f - GJ_HIT - 1) / 6.0)))
    gx, gy = 22 + math.cos(aim) * d, 42 + math.sin(aim) * d
    if f == GJ_HIT:
        speed_lines(c, g, gx, gy, math.cos(aim), math.sin(aim), 1, 5331, count=8, spread=7, length=(8, 16), back=6)
    sword(c, g, gx, gy, aim, t, s=0.92, glint=30 if f in (GJ_AIM + 1, GJ_AIM + 2) else None)
    if f < GJ_HIT:                                                    # a line of light from the point to the heart of it
        ln = c.line(gx + math.cos(aim) * 33, gy + math.sin(aim) * 33, sx, sy) & (((c.x + f) % 3) < 1.5); c.put(ln, KG['gold3'], 0.8); g.add(ln, LG['gold'], 0.5)
    flash_star(c, g, f, GJ_HIT, sx, sy, 20, GLD, LG['gold'], 1.9)
    sparks(c, g, f, GJ_HIT, sx, sy, 5333, 14, (0.9, 2.4), 6, GLD, LG['gold'], gravity=0.08)
    for i in range(3):                                                # and the mana comes back
        x, y = 12 + i * 10.0, 13.0 + math.sin(t * 2 * math.pi + i) * 0.6
        b = GJ_BACK + i * 2
        full = b <= f < 22
        if 0 <= f - b + 3 < 3:
            u = (f - b + 3) / 3.0
            m = c.disc(lerp(sx, x, u), lerp(sy, y, u) - math.sin(u * math.pi) * 6, 1.8); c.put(m, KG['mana3']); g.add(m, LG['mana'], 1.0)
        if full:
            mana_drop(c, g, x, y, size=1.7, gain=1.3)
        else:
            k = 1.0 if f < b else 0.8
            m = (np.abs(c.x - x) / 3.6 + np.abs(c.y - y) / 5.8) <= 1; c.put(dilate(m) & ~m, K['ink'], k); c.put(m, hexc('#101c38'), k); c.put(m & ~erode(m), hexc('#2f4f86'), k)
        flash_star(c, g, f, b, x, y, 8, BLUE, LB, 1.3)
    finish(c, g, t, 5335, KG['gold3'], BLUE[1], LG['gold'])
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Dado del Destino
DD_LAND, DD_OUT = 10, 12


def dado_del_destino_frame(f):
    t = f / FRAMES
    c, g = blank()
    war_table(c, g, t)
    table = c.rect(0, 40, AW - 1, AH - 1); c.put(table, hexc('#1f3a36')); c.put(table & (((c.x + c.y * 3) % 17) < 1), hexc('#2b4e48')); c.put(c.rect(0, 39, AW - 1, 40), KG['gold1']); c.put(c.rect(0, 41, AW - 1, 41), hexc('#14241f'))
    x, base = 44.0, 56.0
    if f < DD_LAND:                                                   # three bounces across the felt
        u = f / DD_LAND
        px = lerp(-8, x, 1 - (1 - u) ** 1.5)
        hop = abs(math.cos(u * 3 * math.pi)) * (30 * (1 - u) ** 1.2)
        py = base - 8 - hop
        sh = ((c.x - px) / 9.0) ** 2 + ((c.y - base) / 2.0) ** 2 <= 1; c.put(sh, K['ink'], 0.6)
        for j in range(1, 4):
            m = c.disc(px - j * 5 * (1 - u) - 2, py - j * 2 * math.sin(u * 3 * math.pi), 4 - j) & (((c.x + c.y) % 2) < 1); c.put(m, K['violet3'], 0.5); g.add(m, L['violet'], 0.3)
        die_in_air(c, g, px, py, u * 9.0, (3, 5, 1, 4, 2, 6)[f % 6], s=2.1)
        if f in (3, 4, 6, 7, 8) and hop < 6:
            for i in range(4):
                c.put(c.disc(px + (i - 1.5) * 5, base, 0.8), hexc('#4f8278'))
    else:
        k = 1.0 if f < 21 else (24 - f) / 4.0
        sh = ((c.x - x) / 15.0) ** 2 + ((c.y - base) / 2.6) ** 2 <= 1; c.put(sh, K['ink'], 0.6 * k)
        settle = (-3, -1, 0)[f - DD_LAND] if f - DD_LAND < 3 else 0
        lay, lg = blank()
        big_die(lay, lg, x, base + settle, 6, 1.0 if f >= DD_OUT - 1 else 0.0)
        m = lay.mask()
        if k < 1:
            m &= c.B < k
        c.px[m] = lay.px[m]; g.px[..., :3] += lg.px[..., :3] * k
        if DD_OUT <= f <= 22:                                         # a six: the three last fates at once
            a = f - DD_OUT
            u = ease_out(min(1.0, (a + 1) / 4.0)); kk = 1.0 if a < 8 else 1 - (a - 7) / 4.0
            bob = math.sin(t * 4 * math.pi) * 0.7
            wx, wy = lerp(x, 15, u), lerp(base - 12, 25, u) + bob       # block
            ward_n(c, g, wx, wy, 9 * u + 2, a=0.95 * kk)
            for i in range(2):                                        # two cards
                cx, cy = lerp(x, 40 + i * 9, u), lerp(base - 12, 18 - i * 2, u) + bob
                paint_card(c, g, cx, cy, wscale=1.0, glow=0.5 * kk, alpha=kk, size=1.25)
            if kk > 0.5:
                for i in range(2):                                    # and mana
                    mana_drop(c, g, lerp(x, 68 + i * 10, u), lerp(base - 12, 25 - i * 3, u) + bob, size=1.8, gain=1.2)
    flash_star(c, g, f, DD_LAND, x, base - 8, 12, (K['white'], KR['iron3']), L['white'], 1.3)
    flash_star(c, g, f, DD_OUT, x, base - 14, 18, GLD, LG['gold'], 1.7)
    sparks(c, g, f, DD_OUT, x, base - 14, 5341, 18, (0.9, 2.6), 7, GLD, LG['gold'], gravity=0.08, spread=(0.2, math.pi - 0.2))
    finish(c, g, t, 5343, KG['gold3'], K['violet3'], LG['gold'])
    if f == DD_LAND:
        shake(c, g, 0, 1)
    return c, g


def big_die(c, g, x, base, face, lit):
    """The die at rest, large: front face with the result, lighter top, darker side."""
    xi, by = int(x) - 2, int(base); n = 17
    front = c.rect(xi - 9, by - n, xi + 8, by)
    front &= ~(((np.abs(c.x - xi) > 8) & ((c.y < by - n + 1) | (c.y > by))))
    top = c.poly([(xi - 9, by - n), (xi + 9, by - n), (xi + 14, by - n - 6), (xi - 4, by - n - 6)])
    side = c.poly([(xi + 9, by - n), (xi + 14, by - n - 6), (xi + 14, by - 5), (xi + 9, by + 1)])
    m = front | top | side
    c.put(outline_mask(m), K['ink'])
    c.put(top, hexc('#efeaf6')); c.put(side, hexc('#7f7894')); c.put(front, hexc('#cfc8de')); c.put(front & ~shift(front, 1, 0), hexc('#efeaf6')); c.put(front & ~shift(front, 0, -1), hexc('#a8a0bd'))
    c.put(c.disc(xi + 2.5, by - n - 3, 1.6) & top, hexc('#8d2436')); c.put(c.disc(xi + 11.5, by - n + 4, 1.4) & side, hexc('#55221f')); c.put(c.disc(xi + 11.5, by - 6, 1.4) & side, hexc('#55221f'))
    for px in (-1, 1):
        for py in (-1, 0, 1):
            q = c.disc(xi + px * 4.3, by - 8 + py * 5.0, 1.7)
            c.put(q, hexc('#8d2436') if lit <= 0 else KG['gold2']); c.put(c.disc(xi + px * 4.3, by - 8 + py * 5.0, 0.8), hexc('#55131f') if lit <= 0 else K['white'])
            if lit > 0:
                g.add(q, LG['gold'], 1.2)


# ---------------------------------------------------------------------------------------- Tregua
def tregua_frame(f):
    t = f / FRAMES
    c, g = blank()
    snowy_pass(c, g, t)
    base = 56.0
    # the sigil above: its eye closes and stays so while the flag waves
    sx, sy = 72.0, 17.0
    shut = 0.0 if f < 4 else min(1.0, (f - 3) / 3.0) if f < 18 else max(0.0, 1 - (f - 17) / 3.0)
    foe_sigil(c, g, sx, sy, t, r=9.0, a=1.0 - 0.45 * shut)
    if shut > 0:
        lid = c.disc(sx, sy, 4.0); c.put(lid & (c.y < sy - 4 + 8 * shut), K['ink'])
        if shut > 0.8:
            line = (np.abs(c.y - sy - 1.2 + ((c.x - sx) ** 2) * 0.10) < 0.7) & (np.abs(c.x - sx) < 4.2); c.put(line, KW['crim5']); g.add(line, LW['crimson'], 0.6)
        for i in range(2):                                            # asleep
            u = ((f - 7) / 11.0 + i * 0.5) % 1.0
            if 7 <= f <= 17:
                zx, zy = int(sx + 8 + u * 5), int(sy - 6 - u * 8)
                z = c.rect(zx, zy, zx + 2, zy) | c.pixel(zx + 1.5, zy + 1.5) | c.rect(zx, zy + 2, zx + 2, zy + 2); c.put(z, K['violet4'], 1 - u); g.add(z, L['violet'], 0.6 * (1 - u))
    drift = ((c.x - 36) / 34.0) ** 2 + ((c.y - base - 5) / 8.0) ** 2 <= 1
    # two swords planted, crossed, the points in the snow
    for bx, an, tint in ((25.0, 1.27, False), (47.0, math.pi - 1.27, True)):
        lab = sword(c, g, bx, 27.0, an, t, s=0.92, rune_gain=0.25)
        if tint:
            m = lab > 0; g.add(m, LW['crimson'], 0.12); c.put(m & (((c.x + c.y) % 5) < 1), KW['crim3'], 0.5)
    c.put(drift, hexc('#9fb6dc')); c.put(drift & (c.y < base + 1), hexc('#dbe7fb')); c.put(drift & ~shift(drift, 0, 1), K['white'])
    # the flag, tied where they cross
    pole = c.rect(35, 9, 36, 56) & ~drift; c.put(dilate(pole) & ~pole & ~drift, K['ink']); c.put(pole, hexc('#7a5236')); c.put(pole & (c.x < 36), hexc('#a9784f'))
    knob = c.disc(36, 8, 2.0); c.put(outline_mask(knob), K['ink']); c.put(knob, KG['gold2'])
    dx = c.x - 37
    wave = np.sin(dx * 0.32 - t * 4 * math.pi) * (0.4 + dx * 0.09)
    cloth = (dx >= 0) & (dx <= 21) & (c.y >= 11 + wave) & (c.y <= 25 + wave * 1.2) & ~((dx > 17) & (((c.y - wave).astype(int) % 5) < 2))
    c.put(dilate(cloth) & ~cloth, K['ink']); c.put(cloth, hexc('#e6ecfb')); fold = np.cos(dx * 0.32 - t * 4 * math.pi)
    c.put(cloth & (fold > 0.45), K['white']); c.put(cloth & (fold < -0.45), hexc('#a9b7da')); g.add(cloth, L['white'], 0.10)
    tie = c.disc(36, 47, 2.6); c.put(outline_mask(tie) & ~drift, K['ink']); c.put(tie & ~drift, K['white']); c.put(tie & (c.x > 36) & ~drift, hexc('#a9b7da'))
    if 4 <= f <= 11:                                                  # silence goes out from it
        a = f - 4; r = 8 + a * 6.5; ring = ellipse_ring(c, 36, 47, r, r * 0.55, 0.7); k = 0.8 * (1 - a / 8.0); c.put(ring, hexc('#dbe7fb'), k); g.add(ring, L['white'], 0.6 * k)
    snowfall(c, g, t, count=26)
    finish(c, g, t, 5353, hexc('#dbe7fb'), K['violet3'], L['white'], n=3, gain=0.2)
    return c, g


# ---------------------------------------------------------------------------------------- Comodín
CM_KINDS = ('attack', 'skill', 'power')
CM_LIGHT = {'attack': (CRIM, LW['crimson']), 'skill': (BLUE, LB), 'power': (VIO, L['violet'])}


def comodin_frame(f):
    t = f / FRAMES
    c, g = blank()
    theatre(c, g, t)
    step, a = f // 8, f % 8
    now, nxt = CM_KINDS[step], CM_KINDS[(step + 1) % 3]
    x, y = 44.0, 44.0 + math.sin(t * 2 * math.pi) * 0.6
    # the card that was just played goes by and the joker takes its face
    if a <= 4:
        u = a / 4.0
        type_card(c, g, lerp(80, 74, min(1, u * 2)), 30.0, nxt, glow=0.5, alpha=1 - u * 0.8, size=1.2)
        for j in range(4):
            v = max(0.0, u - j * 0.09)
            m = c.disc(lerp(74, x + 6, v), lerp(30, y - 2, v) - math.sin(v * math.pi) * 7, 2.0 - j * 0.4); c.put(m, CM_LIGHT[nxt][0][0] if j == 0 else CM_LIGHT[nxt][0][1], 1 - j * 0.2); g.add(m, CM_LIGHT[nxt][1], 0.9 - 0.2 * j)
    k = 0.0 if a < 4 else (a - 3) / 4.0
    ws = abs(math.cos(k * math.pi)); face = now if k < 0.5 else nxt
    size = 2.4
    type_card(c, g, x, y, face, wscale=max(0.1, ws), glow=0.35 + (0.9 if a in (5, 6) else 0.0), size=size)
    if ws > 0.85:
        big_type(c, g, x, y, face)
    cols, light = CM_LIGHT[nxt]
    jester_cap(c, g, t, x, y - 16.5 + (-1.5 if a in (5, 6) else 0), jingle=math.sin(a * 2.4) * (1.8 if a in (5, 6, 7) else 0.0), glow=0.6)
    flash_star(c, g, f, step * 8 + 5, x, y, 15, cols, light, 1.6)
    sparks(c, g, f, step * 8 + 5, x, y, 5361 + step, 12, (0.9, 2.3), 5, cols, light, gravity=0.06)
    finish(c, g, t, 5365, KG['gold3'], K['violet3'], LG['gold'])
    return c, g


def big_type(c, g, x, y, kind):
    """The sign of a card's type, large: a sword, a shield or a star."""
    c.put((np.abs(c.x - x) < 5) & (np.abs(c.y - y) < 5), {'attack': KW['crim3'], 'skill': hexc('#2756a8'), 'power': K['violet1']}[kind])
    if kind == 'attack':
        for m, col in blade_glyph(c, x, y, -0.95, 20.0):
            c.put(m, col)
        return
    if kind == 'skill':
        dx = np.abs(c.x - x)
        m = (dx <= 6) & (c.y >= y - 8) & (c.y <= y + 1) | (c.y > y + 1) & (c.y <= y + 9) & (dx <= 6 - (c.y - y - 1) * 0.72)
        c.put(outline_mask(m), K['ink']); c.put(m, hexc('#8fc4ff')); c.put(m & (c.x > x), hexc('#4f86d8')); c.put(m & ~erode(m), K['white'])
        return
    d = np.abs(c.x - x) * np.abs(c.y - y) * 0.55 + np.maximum(np.abs(c.x - x), np.abs(c.y - y)) * 0.6
    m = d <= 5.0; c.put(outline_mask(m), K['ink']); c.put(m, K['violet4']); c.put(d <= 2.4, K['white']); g.add(m, L['violet'], 0.4)


# ---------------------------------------------------------------------------------------- Herencia Maldita
HM_OPEN, HM_CURSE = 3, 11


def heirloom(c, g, x, y, lid, breath):
    """A small black coffer with a family crest: lid 0..1 lifts on its hinge."""
    body = c.rect(int(x) - 17, int(y), int(x) + 17, int(y) + 13)
    c.put(outline_mask(body), K['ink']); c.put(body, hexc('#2b2036')); c.put(body & (c.y < y + 2), hexc('#463456')); c.put(body & (((c.x - x + 17) % 12) < 1.2), hexc('#1b1424'))
    for bx in (x - 15, x + 15):
        c.put(body & (np.abs(c.x - bx) <= 1.6), KG['gold1']); c.put(body & (np.abs(c.x - bx) <= 0.6), KG['gold2'])
    c.put(body & (c.y > y + 11.5), KG['gold1'])
    crest = (np.abs(c.x - x) <= 3.4) & (c.y >= y + 2.5) & (c.y <= y + 9.5 - np.maximum(0, np.abs(c.x - x) - 1) * 0.9); c.put(crest, KG['gold2']); c.put(crest & (np.abs(c.x - x) < 1) , KW['crim3']); g.add(crest, LW['crimson'], 0.4 + 0.8 * breath)
    h = 7.0
    if lid <= 0.05:
        top = c.rect(int(x) - 18, int(y - h), int(x) + 18, int(y) - 1)
        c.put(outline_mask(top), K['ink']); c.put(top, hexc('#3a2b49')); c.put(top & (c.y < y - h + 1.5), hexc('#5d4770')); c.put(top & (np.abs(np.abs(c.x - x) - 15) <= 1.6), KG['gold1'])
    else:
        up = 13 * lid
        top = c.poly([(x - 18, y - 1), (x + 18, y - 1), (x + 15, y - 1 - up), (x - 15, y - 1 - up)])
        c.put(outline_mask(top), K['ink']); c.put(top, hexc('#1b1424')); c.put(top & ~erode(top), KG['gold1'])
        inside = c.rect(int(x) - 15, int(y) - 1, int(x) + 15, int(y)); c.put(inside, K['ink'])


def herencia_maldita_frame(f):
    t = f / FRAMES
    c, g = blank()
    attic_room(c, g, t)
    x, y = 44.0, 44.0
    lid = 0.0 if f < HM_OPEN else ease_out(min(1.0, (f - HM_OPEN + 1) / 3.0)) if f < 21 else 1 - (f - 20) / 4.0
    curse = f >= HM_CURSE
    if lid > 0.3:                                                     # blue light first, then something else
        beam = c.poly([(x - 14, y - 2), (x + 14, y - 2), (x + 30, -2), (x - 30, -2)])
        col, lt = (K['violet1'], L['violet']) if curse else (hexc('#2f6fd0'), LB)
        c.put(beam & (((c.x + c.y * 2) % 4) < 1), col, 0.4 * lid); g.add(beam, lt, 0.14 * lid)
    heirloom(c, g, x, y, lid, 1.0 if curse and f < 21 else 0.0)
    for i in range(2):                                                # +2 of mana, as promised
        a = f - HM_OPEN - 2 - i
        if a >= 0 and f <= 21:
            u = ease_out(min(1.0, (a + 1) / 5.0))
            px, py = lerp(x, x + (-24 if i == 0 else 24), u), lerp(y, 22, u) - math.sin(u * math.pi) * 6 + math.sin(t * 4 * math.pi + i) * 0.7
            mana_drop(c, g, px, py, size=2.1 if f < 20 else 2.1 - 0.6 * (f - 19), gain=1.3)
            flash_star(c, g, f, HM_OPEN + 6 + i, px, py, 8, BLUE, LB, 1.3)
    if HM_CURSE <= f <= 22:                                           # and the rest of the inheritance
        a = f - HM_CURSE
        u = ease_out(min(1.0, (a + 1) / 6.0)); k = 1.0 if f < 20 else (23 - f) / 4.0
        cx, cy = x, lerp(y, 20, u) + math.sin(t * 4 * math.pi) * 0.6
        for i in range(9):                                            # its black breath
            v = (t * 3 + i * 0.37) % 1.0
            th = i * 2.4
            m = c.disc(cx + math.cos(th) * (9 + v * 7), cy + 6 - v * 20 + math.sin(th) * 6, 2.8 * (1 - v) + 0.6); c.put(m, K['ink'], 0.75 * (1 - v) * k); rim = dilate(m) & ~m; c.put(rim & (((c.x + c.y) % 3) < 1), KW['crim3'], 0.6 * (1 - v) * k)
        gashed_card(c, g, cx, cy, size=2.0, alpha=k, bleed=0.0)
        g.add(c.disc(cx, cy, 15), LW['crimson'], 0.14 * k)
    flash_star(c, g, f, HM_CURSE + 5, x, 20, 13, CRIM, LW['crimson'], 1.4)
    sparks(c, g, f, HM_CURSE, x, y - 3, 5371, 14, (0.8, 2.2), 7, (KW['crim4'], KW['crim2'], K['violet1']), LW['crimson'], gravity=-0.03, spread=(0.4, math.pi - 0.4))
    finish(c, g, t, 5373, BLUE[1], KW['crim4'], LB)
    return c, g


# ---------------------------------------------------------------------------------------- Carta de Despedida
CD_FOLD, CD_SEAL, CD_FLY = 4, 9, 13


def carta_de_despedida_frame(f):
    t = f / FRAMES
    c, g = blank()
    sea_cliff(c, g, t)
    fly = 0.0 if f < CD_FLY else (f - CD_FLY + 1) / 8.0
    x, y = 42.0, 39.0 + math.sin(t * 2 * math.pi) * 0.7
    s = 1.0
    if fly > 0:
        u = min(1.0, fly) ** 1.5
        x, y, s = lerp(42, 14, u), lerp(39, 9, u) - math.sin(u * math.pi) * 5, 1.0 - 0.72 * u
    fade = 1.0
    if f >= 21:                                                       # a new sheet for the next goodbye
        fade = (f - 20) / 3.0; x, y, s = 42.0, 39.0, 1.0
    wings = CD_FLY - 1 <= f < 21
    if fly > 0 and f < 21:                                            # stardust behind it
        for i in range(14):
            v = max(0.0, min(1.0, fly) - i * 0.05) ** 1.5
            m = c.pixel(lerp(42, 14, v) + math.sin(i * 2.3) * 2.5, lerp(39, 9, v) - math.sin(v * math.pi) * 5 + math.cos(i * 1.9) * 2.5 + 2); c.put(m, KG['gold3'] if i % 2 else K['violet4'], 1 - i / 15.0); g.add(m, LG['gold'], 0.9 * (1 - i / 15.0))
    if f < 21 and fly >= 1.0:
        star4(c, g, x, y, 5 if f % 2 else 3, core=K['white'], col=KG['gold3'], edge=KG['gold2'], light=LG['gold'])
        finish(c, g, t, 5383, KG['gold3'], K['violet3'], LG['gold'])
        return c, g
    if wings:                                                         # two wings of light
        fl = math.sin(f * 2.1) * 0.35
        for side in (-1, 1):
            for j in range(3):
                th = -math.pi / 2 + side * (0.75 + j * 0.42 + fl); ln = (15 - j * 3) * s
                m = c.poly([(x + side * 13 * s, y - 2 * s), (x + side * 13 * s + math.cos(th - 0.2) * ln * 0.6, y + math.sin(th - 0.2) * ln * 0.6), (x + side * 13 * s + math.cos(th) * ln, y + math.sin(th) * ln), (x + side * 13 * s + math.cos(th + 0.25) * ln * 0.55, y + math.sin(th + 0.25) * ln * 0.55)])
                c.put(m, K['violet4'], 0.85); c.put(m & ~erode(m), K['white'], 0.9); g.add(m, L['violet'], 0.5)
    w, h = 17.0 * s, 11.0 * s
    if f < CD_FOLD or f >= 21:                                        # open: a page, the ink still wet, the card on it
        page = (np.abs(c.x - x) <= w - 1) & (c.y >= y - 21) & (c.y <= y + 11)
        c.put(outline_mask(page), K['ink'], fade); c.put(page, PAPER[2], fade); c.put(page & (c.x > x + w - 4), PAPER[1], fade); c.put(page & ~shift(page, 0, -1), PAPER[1], fade)
        for i in range(4):
            ln = page & (np.abs(c.y - (y - 18 + i * 3)) < 0.6) & (np.abs(c.x - x) < 12 - (i * 5) % 4) & ((np.floor(c.x * 0.7 + i) % 5) != 0); c.put(ln, K['violet1'], fade)
        if f < CD_FOLD:
            paint_card(c, g, x, y - 0.5, glow=0.6, size=1.35)
        else:
            paint_card(c, g, x, y - 0.5, glow=0.4 * fade, alpha=fade, size=1.35)
    else:                                                             # folded over it: an envelope
        k = min(1.0, (f - CD_FOLD + 1) / 3.0)
        env = (np.abs(c.x - x) <= w) & (np.abs(c.y - y) <= h)
        c.put(outline_mask(env), K['ink']); c.put(env, PAPER[1]); c.put(env & (c.y > y) & (np.abs(c.x - x) < (c.y - y) * 1.5 + 2), PAPER[2]); c.put(env & ~erode(env), PAPER[0])
        for side in (-1, 1):
            c.put(c.line(x + side * w, y + h, x + side * 3 * s, y) & env, PAPER[0])
        ft = lerp(-h - 9 * s, 0.35 * h, k)                            # the flap comes down
        flap = c.poly([(x - w, y - h), (x + w, y - h), (x, y + ft)])
        c.put(outline_mask(flap) & (env | (c.y < y - h)), K['ink'] if k < 1 else PAPER[0]); c.put(flap, PAPER[2]); c.put(flap & ~shift(flap, 0, -1), PAPER[0])
        if f >= CD_SEAL - 2:
            drop = f < CD_SEAL
            r = (1.6 if drop else 4.2) * s
            sy = y + 1 * s if not drop else lerp(y - 26, y, (f - CD_SEAL + 3) / 3.0)
            wax = c.disc(x, sy, r) | (c.disc(x + 2.6 * s, sy + 2.6 * s, 1.6 * s) if not drop else c.disc(x, sy, r)); c.put(outline_mask(wax), K['ink']); c.put(wax, KW['crim3']); c.put(wax & ~shift(wax, 1, 1), KW['crim5']); g.add(wax, LW['crimson'], 0.6)
            if not drop and s > 0.6:
                st = c.rect(int(x) - 1, int(sy), int(x) + 1, int(sy)) | c.rect(int(x), int(sy) - 1, int(x), int(sy) + 1); c.put(st, KG['gold3']); g.add(st, LG['gold'], 0.8)
    flash_star(c, g, f, CD_SEAL, x, y + 1, 13, CRIM, LW['crimson'], 1.5)
    flash_star(c, g, f, CD_FLY, x, y, 12, VIO, L['violet'], 1.4)
    finish(c, g, t, 5383, KG['gold3'], K['violet3'], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Turno Robado
TR_TURN, TR_PAY = (6, 10), (15, 19)


def great_glass(c, g, x, y, th, top, stream, glow):
    """A big hourglass: gold plates, two posts, glass bulbs; th = its turn, top = sand left in the upper bulb."""
    co, si = math.cos(th), math.sin(th)
    dx, dy = c.x - x, c.y - y
    lx, ly = dx * co + dy * si, -dx * si + dy * co
    plates = (np.abs(lx) <= 14) & (np.abs(np.abs(ly) - 21) <= 2.0)
    posts = (np.abs(np.abs(lx) - 12) <= 1.0) & (np.abs(ly) <= 19)
    q = np.clip(np.abs(ly) / 18.0, 0, 1)
    half = 1.3 + 8.6 * np.sin(np.clip(q, 0, 1) ** 0.75 * math.pi * 0.62) ** 1.2
    glass = (np.abs(lx) <= half) & (np.abs(ly) <= 18.6)
    m = plates | posts | glass
    c.put(dilate(m) & ~m, K['ink'])
    c.put(glass, hexc('#1b2a4a')); c.put(glass & (lx < -half * 0.55), hexc('#6f8fc4')); c.put(glass & (lx > half * 0.7), hexc('#33507f'))
    inner = np.abs(lx) <= half - 1.2
    up, dn = (ly < 0), (ly > 0)
    if math.cos(th) < 0:
        up, dn = dn, up
    a = np.abs(ly)
    s_top = glass & inner & up & (a <= 16.5 * top) & (a > 0.5)
    s_bot = glass & inner & dn & (a >= 18.0 - 15.0 * (1 - top) - np.maximum(0, 5 - np.abs(lx)) * 0.5)
    sand = s_top | s_bot
    c.put(sand, KG['gold2']); c.put(sand & (lx < -1), KG['gold3']); c.put(sand & (lx > half * 0.5), KG['gold1']); g.add(sand, LG['gold'], 0.18 + 0.5 * glow)
    if stream:
        st = glass & dn & (np.abs(lx) < 0.7); c.put(st, KG['gold3']); g.add(st, LG['gold'], 0.7)
    c.put(plates, KG['gold1']); c.put(plates & ~shift(plates, 0, 1), KG['gold3']); c.put(posts, KG['gold1']); c.put(posts & (lx < 0), KG['gold2'])
    shine = glass & (np.abs(lx + half * 0.55) < 0.7) & (np.abs(a - 11) < 4); c.put(shine, K['white'])


def turno_robado_frame(f):
    t = f / FRAMES
    c, g = blank()
    standing_stones(c, g, t)
    x, y = 32.0, 31.0
    a0, a1 = TR_TURN
    if f < a0:
        th, top, stream = 0.0, 0.55 - 0.075 * f, True
    elif f <= a1:
        u = ease_in_out((f - a0 + 1) / (a1 - a0 + 1.0)); th, top, stream = math.pi * u, 0.12, False
        if u >= 0.5:
            th, top = math.pi * u, 0.88
    else:
        th, top, stream = math.pi, 0.88 - 0.023 * (f - a1), True
    # a symmetric glass: turned over it is the same one, so the loop closes on the sand alone
    if f > a1:
        th = 0.0
        top = 0.88 - (0.88 - 0.55) * (f - a1) / (FRAMES - a1)
    glow = 1.0 if a0 <= f <= a1 + 1 else 0.0
    if a0 <= f <= a1:                                                 # the turn itself, stolen: violet hands of wind
        for i in range(3):
            aa = f * 1.2 + i * 2.1
            ring = ellipse_ring(c, x, y, 26 - i * 2, 26 - i * 2, 0.8) & (((np.arctan2(c.y - y, c.x - x) - aa) % (2 * math.pi)) < 1.5); c.put(ring, K['violet3'] if i else K['cyan3']); g.add(ring, L['violet'], 0.9)
    great_glass(c, g, x, y, th, top, stream, glow)
    flash_star(c, g, f, a1 + 1, x, y, 20, GLD, LG['gold'], 1.7)
    sparks(c, g, f, a1 + 1, x, y, 5391, 16, (0.9, 2.4), 6, (KG['gold3'], K['violet3'], K['cyan3']), LG['gold'], gravity=0.04)
    sx, sy = 73.0, 27.0
    foe_sigil(c, g, sx, sy, t, r=9.0)
    for i, b in enumerate(TR_PAY):                                    # what it costs: he will act twice
        aa = f - b
        if 0 <= aa <= 5:
            r = 10 + aa * 2.6; ring = ellipse_ring(c, sx, sy, r, r, 1.3 - aa * 0.18); k = 1 - aa / 6.0; c.put(ring, KW['crim4'], k); g.add(ring, LW['crimson'], 1.3 * k)
            eye = c.disc(sx, sy, 4.2 - aa * 0.4); c.put(eye, KW['crim5']); c.put(c.disc(sx, sy, 2.0), K['white']); g.add(c.disc(sx, sy, 6), LW['crimson'], 1.0 * k)
        px, py = int(sx) - 5 + i * 10, 47
        on = b <= f < 23
        gl = [m for m in blade_glyph(c, px, py, -0.95, 13.0)]
        for m, col in gl:
            c.put(m, col if on or col is K['ink'] else K['violet0'], 1.0 if on else 0.8)
        if on:
            g.add(gl[1][0], LW['crimson'], 0.8)
        flash_star(c, g, f, b, px, py - 2, 7, CRIM, LW['crimson'], 1.3)
        if b - 3 <= f < b:                                            # the grains it owes fly there
            u = (f - b + 4) / 4.0
            for j in range(4):
                v = max(0.0, u - j * 0.08); m = c.disc(lerp(x + 12, sx - 4, v), lerp(y - 2, sy, v) - math.sin(v * math.pi) * 9, 1.6 - 0.3 * j); c.put(m, KG['gold3'], 1 - 0.2 * j); g.add(m, LG['gold'], 0.8)
    finish(c, g, t, 5393, KG['gold3'], K['violet3'], LG['gold'])
    if f in TR_PAY:
        shake(c, g, 1, 0)
    return c, g


ILLUSTRATIONS = {
    'ultimo_cartucho': ultimo_cartucho_frame, 'talisman_cosido': talisman_cosido_frame, 'semilla_dormida': semilla_dormida_frame,
    'golpe_justo': golpe_justo_frame, 'dado_del_destino': dado_del_destino_frame, 'tregua': tregua_frame, 'comodin': comodin_frame,
    'herencia_maldita': herencia_maldita_frame, 'carta_de_despedida': carta_de_despedida_frame, 'turno_robado': turno_robado_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
