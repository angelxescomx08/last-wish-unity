"""Animated pixel-art illustrations for the strategy cards (Domain StrategyContent; 88x64, 24 frames at 12 fps, seamless loop), fourth
part: the warrior's Carga (the blow she keeps: an orb of gold) and Legión (her Soldados: a helm over a shield with a spear, no body under it).
  contener_el_brazo       Contener el Brazo (el Ataque se guarda): the slash starts, chains of light catch it and it curls up into an orb.
  cerrar_la_guardia       Cerrar la Guardia (escudo y 4 de Carga): two shields close and four sparks stay between them.
  soltar_el_golpe         Soltar el Golpe (suma tu Carga y la gasta): the orb goes into the sword and the blow fills the picture.
  aguantar_la_respiracion Aguantar la Respiración (tu Carga crece un 50 %): the closed helm holds its breath and the orb is half as big again, twice.
  golpe_del_juicio        Golpe del Juicio (tu Carga a todos, sin gastarla): a sword of light comes down on all of them and the orb is still there.
  llamar_a_filas          Llamar a Filas (2 Soldados): the horn sounds and two Soldados stand up out of the mist.
  muro_de_escudos         Muro de Escudos (3 más por Soldado): shields slide in one beside another and what comes at them breaks.
  juramento_de_sangre     Juramento de Sangre (−4 de vida: 2 Soldados): her blood fills a circle in the ground and two rise from it.
  a_la_carga              ¡A la Carga! (cada Soldado golpea): the line lowers its spears and goes through, one blow each.
  la_ultima_reina         La Última Reina (el que muere es un Soldado tuyo): under a crown, each sigil that goes out gets up on her side.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, ellipse_ring
from warrior_art import shake
from rogue_pool_art_3 import slash_line
from warrior_pool_art import foe_sigil, KW, LW, shield, sword, blood_drop, splash, life_heart, contact_shadow, dusk_field, arrow_w
from warrior_pool_art_2 import helm, war_horn, sound_rings, rampart_night, arena_night, blood_altar, graveyard
from warrior_pool_art_3 import order_hall
from warrior_pool_art_4 import ward_n, great_plain, mountain_top, ruined_cathedral
from mage_pool_art import KG, LG, lerp, smoke
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from strategy_art import SILVER, LSILVER
from strategy_art_3 import axes, lance, wound, metal, wood

SOUL = (hexc('#ffffff'), hexc('#a8f0ff'), hexc('#3ea8d8'), hexc('#1c4a78'))


def charge(c, g, x, y, r, t, gain=1.0, a=1.0):
    """The Carga she keeps: a ball of gold light with a crimson heart and two bands that never stop."""
    if r < 0.6:
        return
    q = np.hypot(c.x - x, c.y - y); m = q <= r; c.put(outline_mask(m), KW['crim2'], a); c.put(m, KW['crim3'], a); c.put(q <= r * 0.86, GOLD[1], a); c.put(q <= r * 0.62, GOLD[0], a); c.put(q <= r * 0.34, K['white'], a); g.add(dilate(m), LG['gold'], 0.9 * gain * a); g.add((q > r) & (q < r * 1.7), LG['gold'], np.clip(1 - (q - r) / (r * 0.7 + 0.01), 0, 1) * 0.45 * gain * a)
    for i in range(2):
        th = t * 2 * math.pi * (2 if i == 0 else -2) + i * 1.3
        for k in range(18):
            b = th + k * 0.13; m = c.pixel(x + math.cos(b) * (r + 2.6), y + math.sin(b) * (r + 2.6) * (0.45 if i else 1.0)); c.put(m, GOLD[0] if k > 9 else KW['crim4'], a * (0.25 + k / 24.0)); g.add(m, LG['gold'], 0.6 * a * k / 18.0)


def soldado(c, g, x, y, t, s=1.0, a=1.0, ang=None, rise=1.0, lit=0.0, spear=True):
    """One Soldado: a spectral spear, a heater shield and a helm with a lit visor over it; rise 0..1 = how much of it has come out of the ground line (y + 13 s)."""
    base = y + 13 * s; c2, g2 = blank(); yy = y + (1 - rise) * 26 * s
    if spear:
        an = -math.pi / 2 if ang is None else ang; bx, by = (x + 8.5 * s, yy + 12 * s) if ang is None else (x, yy + 3 * s); u, v = axes(c, bx, by, an); ln = 34 * s; h = (u >= -8 * s) & (u <= ln) & (np.abs(v) <= 0.6 + 0.3 * s); tip = (u > ln) & (u <= ln + 8 * s) & (np.abs(v) <= 2.6 * s * (ln + 8 * s - u) / (8 * s)); c2.put(outline_mask(h | tip), K['ink']); c2.put(h, SOUL[2]); c2.put(tip, SOUL[0]); g2.add(tip, LB, 0.8)
    dx, dy = (c.x - x) / s, (c.y - yy) / s; sh = (np.abs(dx) <= 7) & (dy >= -1) & (dy <= 13 - np.clip(np.abs(dx) - 0.5, 0, 9) ** 1.35 * 0.72); c2.put(outline_mask(sh), K['ink']); c2.put(sh, SOUL[1]); inn = erode(sh); c2.put(inn, SOUL[3]); c2.put(inn & (dx < 0), hexc('#2a6a9c')); c2.put(inn & ((np.abs(dx) < 0.9) | (np.abs(dy - 3.4) < 0.9)), SOUL[1])
    hm = (np.hypot(dx / 5.6, (dy + 6) / 6.2) <= 1) & (dy <= -2.2) | (np.abs(dx) <= 4.6) & (dy > -4) & (dy <= -0.5); c2.put(outline_mask(hm), K['ink']); c2.put(hm, SOUL[2]); c2.put(hm & (dx < -0.5), SOUL[1]); c2.put(hm & (np.abs(dy + 9.0) < 0.6), GOLD[1]); vis = hm & (np.abs(dy + 5.2) <= 0.7) & (np.abs(dx) <= 3.6); c2.put(vis, K['ink']); c2.put(vis & (np.abs(np.abs(dx) - 1.8) < 0.9), SOUL[0]); pl = (np.abs(dx + 0.4 - (dy + 12) * -0.35) <= 1.1) & (dy >= -16) & (dy <= -11.5); c2.put(outline_mask(pl), K['ink']); c2.put(pl, KW['crim4']); g2.add(sh | hm, LB, 0.28 + 0.9 * lit); g2.add(vis, LB, 1.2)
    m = (c2.px[..., 3] > 0.5) & (c.y <= base); fade = c.B < a; m &= fade; c.px[m] = c2.px[m]; g.px[m, :3] += g2.px[m, :3]
    if lit > 0.05:
        c.put(m, SOUL[0], min(0.8, lit))


def mist(c, g, x, y, w, f, seed=0, a=0.7):
    for i in range(6):
        px = x + math.sin((f / 24.0 + i * 0.31 + seed) * 2 * math.pi) * w * 0.5 + (i - 2.5) * w * 0.3; m = ((c.x - px) / (w * 0.32)) ** 2 + ((c.y - y - (i % 2)) / 2.0) ** 2 <= 1; c.put(m, SOUL[3], a * 0.6); c.put(m & (c.y < y), SOUL[2], a * 0.35); g.add(m, LB, 0.12)


# ---------------------------------------------------------------------------------------- La Carga
def contener_el_brazo_frame(f):
    t = f / FRAMES; c, g = blank(); arena_night(c, g, t); x, y = 60.0, 27.0; px, py = 18.0, 46.0; w = 0.0 if f < 3 else ease_out((f - 2) / 3.0) if f < 6 else 1.0 if f < 17 else 1 - ease_in_out((f - 16) / 8.0); sh = (0.05 if f % 2 else -0.05) if 6 <= f < 15 else 0; ang = lerp(-1.75, -0.62, w) + sh
    k = 0.0 if f < 7 else min(1.0, (f - 6) / 8.0) if f < 20 else 1.0
    if 3 <= f < 15:                                                    # the blow that was going out, curling in
        n = 22; r0 = lerp(30, 0, k)
        for i in range(n):
            u = i / (n - 1.0); b = -1.3 + u * 2.2 + k * 5.0 * (1 - u * 0.4); r = r0 * (1 - 0.35 * k * u); cx, cy = lerp(38, x, 0.35 + 0.65 * k), lerp(38, y, 0.35 + 0.65 * k); m = c.disc(cx + math.cos(b) * r, cy + math.sin(b) * r * 0.9, 3.0 * math.sin((u * 0.94 + 0.03) * math.pi) + 0.4); c.put(m, KW['crim4'] if i % 3 else KW['crim5']); g.add(m, LW['crimson'], 0.7)
    if 5 <= f < 16:                                                    # chains of light, from three sides
        q = min(1.0, (f - 4) / 2.0) * (1.0 if f < 13 else 1 - (f - 12) / 4.0)
        for (x0, y0) in ((88, 4), (88, 56), (40, 0)):
            dx, dy = x - x0, y - y0; ln = math.hypot(dx, dy); steps = int(ln / 3.4)
            for i in range(steps):
                u = i / float(steps)
                if u < q:
                    qx, qy = x0 + dx * u + math.sin(f * 2.1 + i) * 0.5, y0 + dy * u; m = c.disc(qx, qy, 1.7) & ~c.disc(qx, qy, 0.6) if i % 2 == 0 else c.disc(qx, qy, 0.9); c.put(dilate(m) & ~m, K['ink']); c.put(m, GOLD[0]); g.add(m, LG['gold'], 0.7)
    sword(c, g, px, py, ang, t, blade=30.0, s=1.05, fury=1.0 if 3 <= f < 10 else 0.0)
    r = 0.0 if f < 9 else 9.0 * min(1.0, (f - 8) / 6.0) if f < 20 else 9.0 * (1 - (f - 19) / 5.0); charge(c, g, x, y, r, t, 1.2); burst(c, g, f, 14, x, y, GOLD, LG['gold'], 7601, arm=22, count=22, reach=24, gravity=0.0); burst(c, g, f, 6, x, y, CRIM, LW['crimson'], 7602, arm=14, count=12, reach=16)
    if f in (6, 7):
        shake(c, g, -1, 0)
    finish(c, g, t, 7603, GOLD[0], KW['crim4'], LG['gold']); return c, g


def cerrar_la_guardia_frame(f):
    t = f / FRAMES; c, g = blank(); order_hall(c, g, t); hit = 7; k = (f / 7.0) ** 1.6 if f < hit else 1.0 if f < 19 else 1 - ease_in_out((f - 18) / 6.0); rec = 1.5 * math.exp(-(f - hit) * 0.7) * math.cos((f - hit) * 2.0) if hit <= f < 14 else 0.0; d = lerp(31, 13.5, k) + rec
    for s in (-1, 1):
        shield(c, g, 44 + s * d, 30, W=11.5, H=34.0, flash=max(0.0, 1 - (f - hit) / 3.0) if hit <= f < 11 else 0.0)
    if f >= hit:
        a = f - hit; ward_n(c, g, 44, 30, 18 + min(6, a * 2), a=max(0.0, 1 - a / 10.0))
    for i in range(4):                                                 # four of Carga
        b = 9 + i * 2; a = f - b; yy = 49.0; tx = 26 + i * 12
        if a >= 0 and f < 22:
            u = ease_out(min(1.0, a / 3.0)); charge(c, g, lerp(44, tx, u), lerp(26, yy + 5, u) - math.sin(u * math.pi) * 6, 3.6 + (1.4 if a == 3 else 0), t + i * 0.2, 1.1); flash_star(c, g, f, b + 3, tx, yy + 5, 8, GOLD, LG['gold'], 1.2)
    burst(c, g, f, hit, 44, 28, BLUE, LB, 7611, arm=25, count=24, reach=26, gravity=0.0); sparks(c, g, f, hit, 44, 28, 7612, 14, (1.0, 2.8), 7, WARM, LG['gold'], gravity=0.2)
    if f == hit:
        shake(c, g, 0, 1)
    finish(c, g, t, 7613, GOLD[0], BLUE[0], LG['gold']); return c, g


def soltar_el_golpe_frame(f):
    t = f / FRAMES; c, g = blank(); arena_night(c, g, t); hit = 12; fx, fy = 67.0, 26.0; foe_sigil(c, g, fx, fy, t, r=11.0, hit=f - hit if f >= hit else -99); px, py = 21.0, 47.0; w = 0.0 if f < 8 else ((f - 7) / 5.0) ** 1.8 if f <= hit else 1.0 if f < 17 else 1 - ease_in_out((f - 16) / 8.0); ang = lerp(-2.3, -0.35, w) - (0.16 * min(1, f / 7.0) if f < 8 else 0)
    full = 1.0 if 5 <= f <= 16 else 0.0; tipx, tipy = px + math.cos(ang) * 36, py + math.sin(ang) * 36
    if 8 <= f <= 15:                                                   # everything she kept, in one go
        fade = 1.0 if f <= hit else 1 - (f - hit) / 4.0
        for i in range(30):
            b = ang - i * 0.065
            if b > -2.5:
                for r in range(26, 54, 4):
                    m = c.disc(px + math.cos(b) * r, py + math.sin(b) * r, 3.2 - i * 0.07); col = GOLD[0] if r > 42 else GOLD[1] if r > 34 else KW['crim4']; c.put(m, col, fade * (1 - i / 32.0)); g.add(m, LG['gold'], 0.35 * fade * (1 - i / 32.0))
    sword(c, g, px, py, ang, t, blade=34.0, s=1.15, fury=full)
    if 5 <= f <= 16:
        for i in range(8):
            u = (i + 1) / 8.0; m = c.disc(px + math.cos(ang) * 36 * u, py + math.sin(ang) * 36 * u, 2.2 + 0.8 * math.sin(f * 2 + i)); e = m & ~erode(m); c.put(e, GOLD[0], 0.8); g.add(m, LG['gold'], 0.5)
    r = 9.0 if f < 2 else 9.0 * (1 - (f - 1) / 4.0) if f < 5 else 0.0 if f < 20 else 9.0 * (f - 19) / 5.0; ox, oy = (66, 50) if f >= 20 or f < 2 else (lerp(66, tipx, (f - 1) / 4.0), lerp(50, tipy, (f - 1) / 4.0)); ox, oy = (44, 14) if f >= 20 or f < 2 else (lerp(44, tipx, (f - 1) / 4.0), lerp(14, tipy, (f - 1) / 4.0)); charge(c, g, ox, oy, max(0.0, r), t, 1.2)
    if hit <= f <= hit + 6:
        a = f - hit; slash_line(c, g, fx, fy, -0.55, 40, 7.0 * (1 - a / 7.0), (KW['crim3'], GOLD[1], GOLD[0], K['white']), LG['gold'], 1 - a / 8.0); ring(c, g, fx, fy, 10 + a * 7, GOLD[0], LG['gold'], 1 - a / 7.0, 1.4)
    burst(c, g, f, hit, fx, fy, GOLD, LG['gold'], 7621, arm=40, count=40, reach=40); burst(c, g, f, hit + 1, fx, fy, CRIM, LW['crimson'], 7622, arm=20, count=24, reach=26); burst(c, g, f, 5, tipx, tipy, GOLD, LG['gold'], 7623, arm=14, count=12, reach=14)
    if hit <= f <= hit + 2:
        shake(c, g, (2, -2, 1)[f - hit], (1, -1, 0)[f - hit])
    finish(c, g, t, 7624, GOLD[0], KW['crim4'], LG['gold']); return c, g


def aguantar_la_respiracion_frame(f):
    t = f / FRAMES; c, g = blank(); mountain_top(c, g, t); hits = (6, 14); r = 5.0 if f < 6 else lerp(5.0, 7.5, ease_out(min(1.0, (f - 5) / 3.0))) if f < 14 else lerp(7.5, 11.2, ease_out(min(1.0, (f - 13) / 3.0))) if f < 20 else lerp(11.2, 5.0, ease_in_out((f - 19) / 5.0)); hold = f < 20; hx, hy = 23.0, 34.0 + (0.8 if f % 12 < 6 else 0) * (0 if hold else 1); helm(c, g, hx, hy, glow=0.5 + 0.5 * (0.5 + 0.5 * math.sin(t * 6 * math.pi)), t=t, s=1.65)
    x, y = 63.0, 31.0
    for i, h in enumerate(hits):                                       # half as big again
        a = f - h
        if -4 <= a < 0:
            for k in range(10):
                an = k * 2 * math.pi / 10 + i; d = 24 * (-a) / 4.0 + r; m = c.disc(x + math.cos(an) * d, y + math.sin(an) * d, 1.3); c.put(m, GOLD[0]); g.add(m, LG['gold'], 0.8)
        burst(c, g, f, h, x, y, GOLD, LG['gold'], 7631 + i, arm=18 + 6 * i, count=16, reach=20 + 5 * i, gravity=0.0)
    for r2 in (5.0, 7.5, 11.2):
        o = np.abs(np.hypot(c.x - x, c.y - y) - r2 - 4.5) < 0.5; dash = ((np.arctan2(c.y - y, c.x - x) * 4) % 1) < 0.45; c.put(o & dash, GOLD[2], 0.55 if r + 0.2 >= r2 else 0.25)
    charge(c, g, x, y, r, t, 1.1 + 0.3 * (r > 9)); n = 1 if f < 6 else 2 if f < 14 else 3
    if f >= 20:                                                        # and out
        smoke(c, f, 20, hx + 13, hy + 9, count=5, life=6, seed=7634, spread=2.6, rise=0.4, big=1.4, cols=(hexc('#7f93b8'), hexc('#dfe8fa')))
    else:                                                              # cheeks full of it
        for k in range(3):
            a = (f + k * 2) % 6; m = c.pixel(hx + 15 - a, hy + 8 + (k - 1) * 3); c.put(m, hexc('#dfe8fa'), 1 - a / 7.0)
    finish(c, g, t, 7635, GOLD[0], CYA[0], LG['gold']); return c, g


def golpe_del_juicio_frame(f):
    t = f / FRAMES; c, g = blank(); ruined_cathedral(c, g, t); hit = 11; foes = ((11, 50), (33, 54), (55, 54), (77, 50)); z = -46 if f < 5 else lerp(-34, 36, ((f - 4) / 7.0) ** 2) if f < hit else 36.0; a = 1.0 if f < 17 else max(0.0, 1 - (f - 16) / 5.0)
    for i, (sx, sy) in enumerate(foes):
        foe_sigil(c, g, sx, sy, t + i * 0.2, r=6.5, hit=f - hit - 1 if f > hit else -99)
    glow = min(1.0, f / 8.0) if f < hit else a; col = np.abs(c.x - 44) < 13 + 3 * math.sin(t * 6 * math.pi); g.add(col & (c.y < 54), LG['gold'], 0.16 * glow); c.put(col & (((c.x + f) % 5) < 1) & (c.y < 52), GOLD[2], 0.4 * glow)
    if f >= 5 and a > 0.02:                                            # the sword of light, point down
        dx, dy = np.abs(c.x - 44), c.y - z; bl = (dy >= -34) & (dy <= 18) & (dx <= np.minimum(6.0, (18 - dy) * 0.62)); gd = (np.abs(dy + 35) <= 2.0) & (dx <= 15); hd = (dy >= -47) & (dy < -36) & (dx <= 2.0); pm = np.hypot(dx, dy + 49) <= 3.4; m = bl | gd | hd | pm; c.put(outline_mask(m), KW['crim2'], a); c.put(bl, GOLD[0], a); c.put(bl & (dx < 3.6), K['white'], a); c.put(bl & (dx < 0.8), GOLD[1], a); c.put(gd | pm, GOLD[1], a); c.put(gd & (dy < -35), GOLD[0], a); c.put(hd, KW['crim3'], a); g.add(m, LG['gold'], 0.22 * a); g.add(dilate(dilate(m)) & ~m, LG['gold'], 0.8 * a)
    if f >= hit:
        q = f - hit
        for i, (sx, sy) in enumerate(foes):
            burst(c, g, f, hit + 1, sx, sy, GOLD, LG['gold'], 7641 + i, arm=15, count=14, reach=14)
        for i in range(3):
            r = 8 + q * (8 + 3 * i); e = np.abs(np.hypot((c.x - 44), (c.y - 53) * 3.0) - r) < 2.0; c.put(e, GOLD[0] if i == 0 else KW['crim4'], max(0.0, 0.9 - q * 0.14)); g.add(e, LG['gold'], max(0.0, 0.9 - q * 0.14))
    burst(c, g, f, hit, 44, 52, GOLD, LG['gold'], 7645, arm=34, count=36, reach=40); charge(c, g, 13, 15, 8.0 + (1.0 if f in (hit, hit + 1) else 0), t, 1.2); flash_star(c, g, f, 18, 13, 15, 15, GOLD, LG['gold'], 1.3)                       # still hers
    if f in (hit, hit + 1):
        shake(c, g, 0, 2 if f == hit else -1)
    finish(c, g, t, 7646, GOLD[0], KW['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- La Legión
def llamar_a_filas_frame(f):
    t = f / FRAMES; c, g = blank(); great_plain(c, g, t); blow = 3 <= f < 13; mist(c, g, 60, 57, 30, f, 0.1); p0, p2 = (4.0, 40.0), (27.0, 21.0 - (1 if blow and f % 2 else 0)); bx, by = war_horn(c, g, p0, (20.0, 47.0), p2, flare=1.0 if blow else 0.2) or p2
    for i in range(3):
        sound_rings(c, g, p2[0] + 3, p2[1] - 1, f - 3 - i * 3, life=8, ang=0.35, spread=0.8)
    for i, (sx, b) in enumerate(((50, 8), (73, 12))):
        a = f - b; k = 0.0 if a < 0 else ease_out(min(1.0, (a + 1) / 6.0)) if f < 21 else 1 - ease_in_out((f - 20) / 4.0)
        if k > 0.02:
            soldado(c, g, sx, 43, t, s=1.15, rise=k, lit=max(0.0, 0.8 - a * 0.2) if a >= 5 else 0.5 * (a < 3)); burst(c, g, f, b + 5, sx, 34, (SOUL[0], SOUL[1], SOUL[2]), LB, 7651 + i, arm=18, count=14, reach=20)
        for k2 in range(4):
            if 0 <= a <= 6:
                l = c.line(sx - 9 + k2 * 6, 58, sx - 9 + k2 * 6, 58 - (6 - abs(a - 3)) * 6); c.put(l, SOUL[1], 0.7); g.add(l, LB, 0.6)
    mist(c, g, 60, 60, 34, f, 0.6, 0.9); finish(c, g, t, 7655, SOUL[1], GOLD[0], LB); return c, g


def muro_de_escudos_frame(f):
    t = f / FRAMES; c, g = blank(); rampart_night(c, g, t); xs = (44, 29, 59, 14, 74); born = (0, 2, 4, 6, 8); arr = (11, 14, 17)
    for i in (3, 4, 1, 2, 0):                                          # hers in the middle, the rest close up beside it
        a = f - born[i]; s = -1 if i % 2 else 1; k = 1.0 if i == 0 else 0.0 if a < 0 else ease_out(min(1.0, (a + 1) / 3.0)) if f < 21 else 1 - ease_in_out((f - 20) / 4.0); push = 1.5 if any(0 <= f - h <= 1 for h in arr) and i in (0, 1, 2) else 0
        if i == 0:
            shield(c, g, 44, 41 + push, W=12.0, H=38.0, flash=0.6 if f in arr else 0.0)
        elif k > 0.03:
            soldado(c, g, xs[i] + s * 34 * (1 - k), 38 + push, t, s=1.3, a=1.0, lit=max(0.0, 0.7 - a * 0.25)); flash_star(c, g, f, born[i] + 2, xs[i] - s * 6, 40, 12, SOUL[:3], LB, 1.3)
    ln = c.rect(3, 61, 84, 62); c.put(ln, BLUE[1], 0.8); g.add(ln, LB, 0.6)
    for i, h in enumerate(arr):                                        # what comes at them
        tx = (30, 58, 44)[i]; a = f - h
        if -4 <= a < 0:
            u = (a + 4) / 4.0; px, py = lerp(tx + 14, tx, u), lerp(-12, 25, u); arrow_w(c, g, px, py, 1.95) if False else None; l = c.line(px, py, px + 5, py - 13); c.put(dilate(l) & ~l, K['ink']); c.put(l, KW['crim4']); c.put(c.disc(px, py, 1.6), K['white']); g.add(l, LW['crimson'], 0.8)
        elif 0 <= a <= 5:
            for k2 in range(2):
                s = -1 if k2 else 1; px, py = tx + s * a * 3.4, 25 - 3 * a + 0.8 * a * a; an = a * 1.1 + k2; l = c.line(px, py, px + math.cos(an) * 5, py + math.sin(an) * 5); c.put(dilate(l) & ~l, K['ink']); c.put(l, KW['crim4'])
        burst(c, g, f, h, tx, 25, BLUE, LB, 7661 + i, arm=15, count=12, reach=13)
    finish(c, g, t, 7665, BLUE[0], GOLD[0], LB); return c, g


def juramento_de_sangre_frame(f):
    t = f / FRAMES; c, g = blank(); graveyard(c, g, t); x, y = 44.0, 54.0; drops = (2, 5); fill = 0.0 if f < 5 else min(1.0, (f - 4) / 5.0) if f < 20 else 1 - (f - 19) / 5.0; life_heart(c, g, x, 13, s=1.35, fill=1.0 if f < 2 else 0.8 if f < 5 else 0.62 if f < 20 else 0.62 + 0.38 * (f - 19) / 5.0, flash=1.0 if f in drops else 0.0, beat=1.0 if f in drops else 0.3)
    for i, b in enumerate(drops):
        a = f - b
        if 0 <= a <= 3:
            blood_drop(c, g, x + (i * 2 - 1) * 1.5, lerp(22, 52, (a / 3.0) ** 1.6), s=1.4, stretch=1.0 + 0.3 * a, gain=1.3)
        splash(c, g, f, b + 4, x, 53, seed=7671 + i, count=9)
    for r, w in ((30.0, 0.35), (25.0, 0.3)):                           # the circle drinks it
        e = ellipse_ring(c, x, y, r, r * 0.27, w + 0.25); th = (np.arctan2((c.y - y) * 3.6, c.x - x) / (2 * math.pi) + 0.25) % 1; on = np.abs(th - 0.5) > 0.5 - fill * 0.52; c.put(e, KW['crim1'], 0.9); c.put(e & on, KW['crim5']); g.add(e & on, LW['crimson'], 1.0)
    for k in range(6):
        an = k * math.pi / 3 + 0.4; l = c.line(x + math.cos(an) * 25, y + math.sin(an) * 6.7, x + math.cos(an + 2.09) * 25, y + math.sin(an + 2.09) * 6.7); c.put(l, KW['crim4'], 0.8 * fill); g.add(l, LW['crimson'], 0.5 * fill)
    for i, sx in enumerate((23, 65)):
        a = f - 10 - i * 2; k = 0.0 if a < 0 else ease_out(min(1.0, (a + 1) / 5.0)) if f < 21 else 1 - ease_in_out((f - 20) / 4.0)
        if k > 0.02:
            soldado(c, g, sx, 40, t, s=1.1, rise=k, lit=0.5 if 0 <= a < 3 else 0.0); burst(c, g, f, 14 + i * 2, sx, 32, CRIM, LW['crimson'], 7675 + i, arm=16, count=14, reach=18)
    finish(c, g, t, 7678, KW['crim4'], SOUL[1], LW['crimson']); return c, g


def a_la_carga_frame(f):
    t = f / FRAMES; c, g = blank(); dusk_field(c, g, t); fx, fy = 72.0, 34.0; hits = (9, 12, 15); foe_sigil(c, g, fx, fy, t, r=12.0, hit=last_hit(f, hits))
    for i, (yy, h) in enumerate(((22, 9), (34, 12), (46, 15))):        # one blow each
        go = h - 5; u = 0.0 if f < go else ((f - go + 1) / 6.0) ** 1.5 if f <= h else 1.0 if f < h + 2 else max(0.0, 1 - ease_in_out((f - h - 1) / 7.0)); u = min(1.0, u); sx = lerp(12, 40, u) + (math.sin(f * 1.6 + i) * 0.8 if f < go else 0); hop = -abs(math.sin(f * 1.4 + i * 2)) * 1.8 if go <= f < h else 0
        if go <= f <= h:
            for k in range(3):
                yy2 = int(yy - 4 + k * 5); l = c.rect(int(max(0, sx - 30 + k * 3)), yy2, int(max(0, sx - 9)), yy2); c.put(l, SOUL[1], 0.7); g.add(l, LB, 0.5)
        soldado(c, g, sx, yy + hop, t, s=0.92, ang=0.0 if f >= go - 2 and u > 0 or f >= go - 1 else -0.35, lit=0.5 if f == h else 0.0); burst(c, g, f, h, fx - 5, fy + (i - 1) * 6, (K['white'], SOUL[1], KW['crim4']), LW['crimson'], 7681 + i, arm=16 + 4 * i, count=16 + 4 * i, reach=17 + 4 * i)
    if f in hits:
        shake(c, g, 1, 0)
    finish(c, g, t, 7685, SOUL[1], KW['crim4'], LB); return c, g


def la_ultima_reina_frame(f):
    t = f / FRAMES; c, g = blank(); graveyard(c, g, t); x = 44.0; bob = math.sin(t * 2 * math.pi) * 1.0; y = 13 + bob
    ray = (np.abs(c.x - x) < (c.y - y) * 0.75) & (c.y > y); g.add(ray, LG['gold'], 0.12); c.put(ray & (((c.x - x) / (np.abs(c.y - y) + 1) * 6 + 40 + t * 2) % 1 < 0.10), GOLD[2], 0.35); cr = c.poly([(x - 14, y + 8), (x - 16, y - 6), (x - 8, y + 0.5), (x - 5, y - 9), (x, y - 1), (x + 5, y - 9), (x + 8, y + 0.5), (x + 16, y - 6), (x + 14, y + 8)]); c.put(outline_mask(cr), K['ink']); c.put(cr, GOLD[1]); c.put(cr & (c.x < x), GOLD[0]); c.put(cr & (c.y > y + 5), GOLD[2])
    for dx, dy, col, li in ((0, 4, KW['crim4'], LW['crimson']), (-8, 5, SOUL[1], LB), (8, 5, SOUL[1], LB), (-16, -7, KW['crim4'], LW['crimson']), (16, -7, KW['crim4'], LW['crimson']), (-5, -10, GOLD[0], LG['gold']), (5, -10, GOLD[0], LG['gold'])):
        m = np.abs(c.x - x - dx) + np.abs(c.y - y - dy) <= 2.2; c.put(outline_mask(m) & ~cr, K['ink']); c.put(m, col); c.put(c.pixel(x + dx - 0.5, y + dy - 0.5), K['white']); g.add(m, li, 0.9)
    for i, sx in enumerate((14, 44, 74)):                              # one falls, one gets up
        b = 2 + i * 6; a = f - b; yy = 44.0
        if a < 0 or f >= 22:
            foe_sigil(c, g, sx, yy, t + i * 0.2, r=8.0, a=1.0 if f < 22 else 0.6)
        elif a < 3:
            foe_sigil(c, g, sx, yy, t + i * 0.2, r=8.0 - a * 1.6, hit=a)
        k = 0.0 if a < 2 else ease_out(min(1.0, (a - 1) / 4.0)) if f < 21 else 1 - (f - 20) / 4.0
        if k > 0.02 and a >= 2:
            soldado(c, g, sx, 43, t, s=1.05, rise=k, lit=0.6 if a < 5 else 0.0)
        burst(c, g, f, b, sx, yy, CRIM, LW['crimson'], 7691 + i, arm=14, count=14, reach=14); burst(c, g, f, b + 4, sx, 38, SOUL[:3], LB, 7694 + i, arm=17, count=14, reach=18, gravity=-0.05)
    mist(c, g, 44, 59, 46, f, 0.4, 0.9); finish(c, g, t, 7698, GOLD[0], SOUL[1], LG['gold']); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v)}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
