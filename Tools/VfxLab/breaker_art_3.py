"""Animated pixel-art illustrations for the second lot of cards made to break the game (Domain BreakerContent; 88x64, 24 frames at 12 fps, seamless loop), third part:
cards that grow and cards that make better cards. The wolf is one drawing (`wolf`) at three ages.
  matrioska                  Matrioska (otra con el doble de escudo): the doll opens and a bigger one stands inside its light, three times.
  cachorro_de_lobo           Cachorro de Lobo (a las 3 muertes, Lobo Negro): a pup snaps at a sigil; the third notch lights and its shadow is a great wolf.
  lobo_negro                 Lobo Negro (golpea también a otro): the black wolf bites one sigil and its howl takes the next.
  fenrir                     Fenrir (12 por cada enemigo que haya matado): the chains round the giant snap one by one and the jaws close on the moon.
  chispa_estudiosa           Chispa Estudiosa (1 más cada vez): a spark with a book: each page read makes it bigger.
  chispa_sabia               Chispa Sabia (a todos, dos veces): the spark, now a star of fire over the closed book, strikes three sigils twice.
  herreria_ambulante         Herrería Ambulante (la carta de la izquierda sube de nivel): a cart with an anvil rolls up to a row of cards; the hammer falls on the first.
  ascension                  Ascensión (cada carta, otra con una estrella más): three cards climb a beam of light and come out with one more star.
  la_quimera                 La Quimera (devora una carta para siempre): the three-headed maw closes on a card; its sign lights on the beast's brow.
  colada_de_acero            Colada de Acero (funde la mano en La Devastadora): cards slide into a crucible and it pours a giant blade.
  la_devastadora             La Devastadora (todo lo fundido, al doble): the giant blade, still red, comes down and splits the ground.
  dos_en_una                 Dos en Una (dos iguales se funden): two equal cards cross and one, golden and larger, stays.
  ficha_de_domino            Ficha de Dominó (otra ficha al descarte): a row of tiles falls, and each fall stands a longer row.
  plancha_de_imprenta        Plancha de Imprenta (tres copias falsas): the press comes down on a card and copies slide out of it.
  certificado                Certificado de Autenticidad (una copia falsa pasa a ser auténtica): a seal of wax falls on a copy whose ink was dripping, and it sets in gold.
  filo_de_las_profundidades  Filo de las Profundidades (se duplica cada 2 pisos): a sword goes down a well past the marks of the floors, longer at each one.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, flame
from warrior_art import shake
from rogue_pool_art_3 import slash_line, lantern_alley, night_forest
from rogue_pool_art_4 import attic, nebula
from warrior_pool_art import foe_sigil, shield, sword, KW, LW
from warrior_pool_art_2 import forge_night, dark_wood
from warrior_pool_art_4 import mountain_top, smithy
from mage_pool_art import KG, LG, lerp, smoke, arcane_hall, wizard_tower, bolt_lightning, fire_ball, fire_burst
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB, CRIM_PAL, GOLD_PAL
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit
from combo_art_2 import FIRE
from strategy_art import quill
from strategy_art_5 import card
from breaker_art import HOT, box, times, number, multi, pop_of, grow, night
from breaker_art_2 import gold_star, star5

GREY = (hexc('#aab2c8'), hexc('#6c7490'), hexc('#3c4260'))
BLACK = (hexc('#5a5274'), hexc('#2c2640'), hexc('#15101f'))
SILVER = (hexc('#dfe8ff'), hexc('#8c98c8'), hexc('#434c7c'))


def wolf(c, g, x, y, s=1.0, gape=0.0, cols=GREY, iris=None, light=None, lit=0.8, a=1.0, flip=False, bare=False):
    """A wolf's head from the side, facing right (or left); (x, y) = the hinge of its jaws; gape 0..1 opens them; bare = no neck and a round ear (a lion inside its mane)."""
    iris = HOT[1] if iris is None else iris; light = LG['gold'] if light is None else light; q = -1 if flip else 1; P = lambda pts: c.poly([(x + q * px * s, y + py * s) for px, py in pts]); up = -0.22 * gape; dn = 0.62 * gape
    R = lambda pts, an: [(px * math.cos(an) - py * math.sin(an), px * math.sin(an) + py * math.cos(an)) for px, py in pts]
    neck = P([(-3, -8), (-10, -9), (-15, -4), (-19, -3), (-18, 2), (-23, 5), (-20, 9), (-24, 14), (-19, 17), (-20, 24), (-4, 24), (-5, 17), (-1, 15), (-3, 10), (1, 7)]) if not bare else P([(-12, -6), (-3, -9), (1, 7), (-4, 10), (-11, 7)]); skull_ = P(R([(-7, 2), (-9, -7), (-8, -18) if not bare else (-8, -9.5), (-3, -10.5), (2, -10), (7, -6.5) if not bare else (8, -7.5), (15, -5) if not bare else (16, -6.5), (18, -3), (18, 0), (14, 1.5), (4, 2.5), (0, 3)], up)); ear = P(R([(-7.5, -9), (-7, -15), (-4, -10)], up)); ear = P(R([(-9, -8), (-8.5, -12.5), (-6, -14), (-3.5, -12.5), (-3, -9)], up)) if bare else ear; jaw = P(R([(-4, 1), (3, 3.5), (12, 3), (14, 4.5), (11, 7), (3, 9), (-4, 9)], dn))
    maw = P(R([(-1, 0), (13, 1)], up) + R([(12, 4), (0, 6)], dn)) if gape > 0.08 else np.zeros((AH, AW), bool); tt = np.zeros((AH, AW), bool)
    for k in (4, 8, 12.5):
        tt |= P(R([(k - 1.3, 1.2), (k + 1.3, 1.0), (k, 1.2 + (5.0 if k > 10 else 3.2))], up)); tt |= P(R([(k - 1.6, 4.0), (k + 0.8, 4.0), (k - 0.4, 4.0 - (4.4 if k > 10 else 2.6))], dn))
    m = neck | skull_ | jaw; al = m | maw; c.put(outline_mask(al), K['ink'], a); c.put(maw & ~m, hexc('#4a0f1c'), a); c.put(m, cols[1], a); hi = m & ~shift(m, 1, 2); c.put(hi, cols[0], a); c.put((neck & (c.y > y + 10 * s)) | (jaw & ~shift(jaw, 0, -1)), cols[2], a); c.put(ear, cols[2], a); fur = neck & (((c.x * q * 0.7 + c.y * 1.1) % (4.5 * max(0.6, s))) < 1); c.put(fur, cols[2], a); c.put(tt, K['white'], a) if gape > 0.08 else c.put(tt & jaw, K['white'], a)
    ns = P(R([(16, -3.5), (19, -3), (18.5, -0.5), (16.5, -1)], up)); c.put(ns, K['ink'], a); ex, ey = R([(5, -5)], up)[0]; e = P(R([(2.6, -6.4), (7.4, -4.4), (4.6, -3.6)], up)) | c.pixel(x + q * ex * s, y + ey * s); c.put(dilate(e) & skull_ & ~e, K['ink'], a); c.put(e, iris, a); g.add(e, light, 1.6 * lit * a); return al


def flying_card(c, g, x, y, kind, s, ang=0.0, a=1.0, f=0, **kw):
    card(c, g, x, y, kind, s, ang=ang, a=a, f=f, **kw)


# ---------------------------------------------------------------------------------------- Matrioska
def matrioska_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); hits = (4, 10, 16); n = sum(f >= h for h in hits) if f < 22 else 0; base = 58
    def doll(x, s, lift=0.0, a=1.0, lit=0.0):
        hd = np.hypot((c.x - x) / 1.0, c.y - (base - 25 * s - lift)) <= 7.2 * s; bd = (np.abs(c.x - x) <= 10.5 * s * np.sqrt(np.clip(1 - ((c.y - (base - 10 * s)) / (13.5 * s)) ** 2, 0, 1))) & (c.y <= base); top = bd & (c.y < base - 11 * s); lo = bd & ~top; m = hd | bd
        if lift > 0.5:
            up = shift(top, 0, -int(round(lift))); gl = (np.abs(c.x - x) <= 9 * s) & (c.y > base - 11 * s - lift) & (c.y < base - 9 * s); c.put(gl, HOT[0], a); g.add(gl, LG['gold'], 1.6); m = hd | up | lo; bt = up
        else:
            bt = top
        c.put(outline_mask(m), K['ink'], a); c.put(m, BLUE[2], a); c.put(m & (c.x < x - 3 * s), BLUE[1], a); c.put(m & ~shift(m, 1, 1), BLUE[0], a); fc = np.hypot(c.x - x, c.y - (base - 24 * s - lift)) <= 4.4 * s; c.put(fc, hexc('#f0d8b8'), a); c.put(np.hypot(c.x - x + 1.9 * s, c.y - (base - 24 * s - lift)) <= 0.8, K['ink'], a); c.put(np.hypot(c.x - x - 1.9 * s, c.y - (base - 24 * s - lift)) <= 0.8, K['ink'], a)
        sy = base - 8 * s; sh = (np.abs(c.x - x) <= 4.6 * s) & (c.y >= sy - 5 * s) & (c.y <= sy + 5.5 * s - np.abs(c.x - x) * 1.1); c.put(dilate(sh) & bd & ~sh, GOLD[1], a); c.put(sh, KG['crim3'], a); c.put(sh & (np.abs(c.x - x) < 0.8), GOLD[0], a); g.add(sh, LB, 0.25 + lit); c.put(lo & (np.abs(c.y - (base - 11 * s)) < 1), GOLD[1], a)
    xs = (11, 27, 48, 72); ss = (0.5, 0.78, 1.12, 1.56)
    for i in range(n + 1):
        born = 0 if i == 0 else hits[i - 1]; k = 1.0 if i == 0 else min(1.12, grow(f - born + 1, 3)); nx = hits[i] if i < 3 else 99; lf = max(0.0, 1 - abs(f - nx) / 2.5) * 7 * ss[i] if i < 3 else 0.0
        doll(xs[i], ss[i] * max(0.25, k), lf, 1.0, pop_of(f, born) if i else 0)
    for i, h in enumerate(hits):
        burst(c, g, f, h, xs[i + 1], base - 16 * ss[i + 1], BLUE, LB, 9401 + i, arm=8 + 6 * i, count=8 + 5 * i, reach=9 + 9 * i)
    finish(c, g, t, 9405, BLUE[0], GOLD[0], LB); return c, g


# ---------------------------------------------------------------------------------------- Cachorro de Lobo
def notches(c, g, f, n, total, x, y, born=-9):
    for k in range(total):
        on = k < n; m = c.poly([(x + k * 8, y), (x + 5 + k * 8, y), (x + 2.5 + k * 8, y + 8)]); c.put(outline_mask(m), K['ink']); c.put(m, K['white'] if on else STONE[1]); c.put(m & (c.x > x + 2.5 + k * 8), GREY[0] if on else STONE[1])
        if on:
            g.add(m, LW['crimson'], 0.5 + pop_of(f, born) * (k == n - 1))


def cachorro_de_lobo_frame(f):
    t = f / FRAMES; c, g = blank(); dark_wood(c, g, t); hit = 7; a = f - hit; fx, fy = 72.0, 41.0; foe_sigil(c, g, fx, fy, t, r=8.5, hit=a)
    k = 0.0 if f < 10 else min(1.0, (f - 10) / 4.0) if f < 19 else max(0.0, (23 - f) / 4.0)
    if k > 0.05:                                                       # what it is going to be
        c2, g2 = blank(); wolf(c2, g2, 46, 30, 1.65, 0.55, (hexc('#2f2a55'), hexc('#1c1838'), hexc('#120e26')), HOT[1], LG['gold'], 1.0); m = c2.px[..., 3] > 0; c.px[m] = c.px[m] * (1 - 0.8 * k) + c2.px[m] * 0.8 * k; g.px += g2.px * k
    u = 0.0 if f < 3 else ease_out(min(1.0, (f - 3) / 4.0)) if f < 11 else max(0.0, 1 - (f - 11) / 5.0); gp = 1.0 if 3 <= f < hit else 0.0 if f >= hit else 0.35 * (f >= 1); wolf(c, g, lerp(27, 53, u), 44 - 4 * math.sin(u * math.pi) + 0.8 * math.sin(t * 4 * math.pi), 0.86, gp, GREY, CYA[1], L['cyan'], 0.8)
    burst(c, g, f, hit, fx, fy, CRIM, LW['crimson'], 9411, arm=12, count=12, reach=13); notches(c, g, f, 3 if hit <= f < 22 else 2, 3, 6, 5, hit); finish(c, g, t, 9412, CYA[1], GOLD[0], L['cyan']); return c, g


# ---------------------------------------------------------------------------------------- Lobo Negro
def lobo_negro_frame(f):
    t = f / FRAMES; c, g = blank(); dark_wood(c, g, t); hit = 7; hit2 = 12; ax, ay, bx, by = 65.0, 37.0, 76.0, 13.0; foe_sigil(c, g, ax, ay, t, r=9.0, hit=f - hit); foe_sigil(c, g, bx, by, t, r=8.0, hit=f - hit2, spin=-1.5)
    u = ease_out(min(1.0, max(0.0, (f - 3) / 4.0))) if f < 14 else max(0.0, 1 - (f - 14) / 6.0); gp = 1.0 if 2 <= f < hit else 0.05 if f < 10 else 0.9 if f < 17 else max(0.0, 0.9 - (f - 16) * 0.2); wolf(c, g, lerp(30, 47, u), 37, 1.35, gp, BLACK, HOT[1], LG['gold'], 1.0)
    for i in range(3):                                                 # the howl that reaches the other
        a = f - 10 - i
        if 0 <= a <= 5:
            r = 8 + a * 8; m = (np.abs(np.hypot(c.x - 58, c.y - 34) - r) <= 1.0) & (c.x > 56) & (c.y < 34) & (np.abs(np.arctan2(34 - c.y, c.x - 58) - 0.85) < 0.45); c.put(m, VIO[0], 1 - a / 6.0); g.add(m, L['violet'], 1.2 * (1 - a / 6.0))
    burst(c, g, f, hit, ax, ay, CRIM, LW['crimson'], 9421, arm=15, count=16, reach=16); burst(c, g, f, hit2, bx, by, VIO, L['violet'], 9422, arm=14, count=14, reach=14); finish(c, g, t, 9423, VIO[0], GOLD[0], L['violet']); return c, g


# ---------------------------------------------------------------------------------------- Fenrir
def fenrir_frame(f):
    t = f / FRAMES; c, g = blank(); mountain_top(c, g, t); mx, my = 72.0, 24.0; hit = 14; moon = c.disc(mx, my, 10.5); eaten = hit <= f < 21
    if not eaten:
        c.put(outline_mask(moon), K['ink']); c.put(moon, hexc('#d8def4')); c.put(c.disc(mx + 3, my + 2, 2.4) | c.disc(mx - 4, my - 3, 1.7), hexc('#a8b0d4')); g.add(moon, L['white'], 0.45)
    u = ease_in_out(min(1.0, max(0.0, (f - 9) / 5.0))) if f < 18 else max(0.0, 1 - (f - 18) / 6.0); gp = 0.25 if f < 9 else lerp(0.25, 1.15, min(1.0, (f - 9) / 3.0)) if f < hit else 0.0 if f < 19 else 0.05 * (f - 18); wolf(c, g, lerp(37, 53, u), 34, 1.95, gp, SILVER, KG['crim5'], LW['crimson'], 1.3)
    for i, b in enumerate((2, 5, 8)):                                  # its chains snap one by one
        if f < b or f >= 22:
            for k in range(6):
                x = 1 + k * 8; y = 30 + i * 11 + 2.5 * math.sin(k * 0.9 + i) - (6 - k) * (1 - i); m = np.abs(np.hypot((c.x - x) / 1.35, c.y - y) - 2.5) <= 0.9; c.put(outline_mask(m), K['ink']); c.put(m, STONE[3] if k % 2 else STONE[2])
        burst(c, g, f, b, 26, 30 + i * 11, (K['white'], STONE[3], STONE[2]), L['white'], 9431 + i, arm=8, count=14, reach=10, gravity=0.18)
    burst(c, g, f, hit, mx, my, (K['white'], SILVER[0], SILVER[1]), L['white'], 9435, arm=24, count=28, reach=24); shake(c, g, 1 if f in (hit, 2, 5, 8) else 0, 1 if f == hit else 0); finish(c, g, t, 9436, SILVER[0], KG['crim4'], L['white']); return c, g


# ---------------------------------------------------------------------------------------- Chispa Estudiosa
def open_book(c, g, x, y, w=20, lit=0.4, cover=None):
    cov = c.poly([(x - w - 2, y - 2), (x, y + 2), (x + w + 2, y - 2), (x + w + 2, y + 9), (x, y + 13), (x - w - 2, y + 9)]); c.put(outline_mask(cov), K['ink']); c.put(cov, hexc('#5a1a2c') if cover is None else cover)
    for sg in (-1, 1):
        p = (np.abs(c.x - (x + sg * w / 2.0)) <= w / 2.0) & (c.y >= y - 3 - 2.2 * np.sin(np.clip(np.abs(c.x - x) / w, 0, 1) * math.pi) + 3 * (1 - np.abs(c.x - x) / w)) & (c.y <= y + 7 + 3 * (1 - np.abs(c.x - x) / w)); c.put(p, hexc('#f6ecd0') if sg < 0 else hexc('#e6d8b4')); c.put(p & (((c.y - np.abs(c.x - x) * -0.12) % 3) < 1) & (np.abs(c.x - x) > 3) & (np.abs(c.x - x) < w - 3), hexc('#b89a78')); g.add(p, LG['gold'], 0.10 * lit)
    c.put(np.abs(c.x - x) + np.abs(c.y - y - 5) * 0.05 < 0.8, hexc('#a8906c'), 0.0)


def chispa_estudiosa_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); reads = (3, 8, 13); n = sum(f >= r for r in reads) if f < 21 else 0; open_book(c, g, 44, 47, 23, 1.0 + n * 0.4)
    for r in reads:                                                    # a page turns
        a = f - r + 3
        if 0 <= a <= 3:
            u = a / 3.0; an = math.pi * u; tx = 44 + 22 * math.cos(an); ty = 47 - 13 * math.sin(an); p = c.poly([(44, 49), (tx, ty - 1), (tx, ty + 9), (44, 58)]); c.put(outline_mask(p), K['ink']); c.put(p, hexc('#fffaf0')); c.put(p & ((c.y % 3) < 1), hexc('#d8c8a4'))
    s = 3.4 + 2.7 * n if f < 21 else lerp(11.5, 3.4, (f - 20) / 4.0); pop = max(pop_of(f, r) for r in reads); y = 27 + 1.2 * math.sin(t * 4 * math.pi) - n; fire_ball(c, g, 44, y, s * (1 + 0.25 * pop), t * 2)
    e = 1.0 if (f % 12) != 11 else 0.0
    for sg in (-1, 1):                                                 # it has eyes, and glasses
        q = c.disc(44 + sg * s * 0.42, y - 0.5, max(1.2, s * 0.26)); c.put(dilate(q) & ~q, K['ink']); c.put(q, K['white'] if e else FIRE[1]); c.put(c.pixel(44 + sg * s * 0.42 + 0.3, y + 0.2), K['ink'])
    c.put(c.line(44 - 1, y - 0.5, 44 + 1, y - 0.5), K['ink'])
    for i, r in enumerate(reads):
        burst(c, g, f, r, 44, y, FIRE, LG['ember'], 9441 + i, arm=9 + 5 * i, count=10 + 4 * i, reach=14 + 5 * i)
    number(c, g, '+1', 74, 19, 2, 0.5 + pop, None, 1.0) if pop > 0 else None
    finish(c, g, t, 9445, FIRE[0], GOLD[0], LG['ember']); return c, g


# ---------------------------------------------------------------------------------------- Chispa Sabia
def chispa_sabia_frame(f):
    t = f / FRAMES; c, g = blank(); wizard_tower(c, g, t); foes = ((13, 45), (44, 53), (75, 45)); w1, w2 = 6, 14; x, y = 44.0, 21.0
    for fx, fy in foes:
        foe_sigil(c, g, fx, fy, t, r=7.5, hit=last_hit(f, (w1, w2)))
    sw = 1.0 + 0.25 * max(pop_of(f, w1 - 2), pop_of(f, w2 - 2)) - 0.1 * (f in (w1 - 3, w2 - 3))
    for k in range(10):                                                # a crown of fire
        an = k * math.pi / 5 + t * math.pi / 5 * 2; r = (20 if k % 2 == 0 else 16) * sw; p = c.poly([(x + math.cos(an) * r, y + math.sin(an) * r), (x + math.cos(an + 0.3) * 10 * sw, y + math.sin(an + 0.3) * 10 * sw), (x + math.cos(an - 0.3) * 10 * sw, y + math.sin(an - 0.3) * 10 * sw)]); c.put(p, FIRE[1]); g.add(p, LG['ember'], 0.8)
    fire_ball(c, g, x, y, 11.5 * sw, t * 2)
    for sg in (-1, 1):
        q = c.disc(x + sg * 4.6, y - 0.5, 2.9); c.put(dilate(q) & ~q, K['ink']); c.put(q, K['white']); c.put(c.disc(x + sg * 4.6, y + 0.4, 1.0), K['ink'])
    c.put(c.line(x - 1, y - 0.5, x + 1, y - 0.5), K['ink'])
    for w in (w1, w2):
        for i, (fx, fy) in enumerate(foes):
            a = f - w + 2
            if 0 <= a <= 3:
                u = min(1.0, (a + 1) / 3.0); beam(c, g, lerp(x, fx, max(0.0, u - 0.55)), lerp(y + 8, fy, max(0.0, u - 0.55)), lerp(x, fx, u), lerp(y + 8, fy, u), FIRE, LG['ember'], 1.0, 2)
            burst(c, g, f, w, fx, fy, FIRE, LG['ember'], 9451 + i + w * 3, arm=13, count=12, reach=13)
    finish(c, g, t, 9458, FIRE[0], VIO[0], LG['ember']); return c, g


# ---------------------------------------------------------------------------------------- Herrería Ambulante
def herreria_ambulante_frame(f):
    t = f / FRAMES; c, g = blank(); dark_wood(c, g, t); hits = (7, 11, 15); hit = last_hit(f, hits); gr = box(c, 0, 57, AW, 63); c.put(gr, hexc('#241a1c')); c.put(box(c, 0, 57, AW, 57), hexc('#4a3630')); x = lerp(-14, 16, ease_out(min(1.0, f / 5.0))) if f < 6 else 16 if f < 19 else lerp(16, -14, ease_in_out((f - 18) / 5.0)); wr = x * 0.35
    bd = c.poly([(x - 13, 45), (x + 10, 45), (x + 8, 52), (x - 11, 52)]); ro = c.poly([(x - 14, 24), (x - 6, 19), (x + 8, 19), (x + 12, 24), (x + 12, 27), (x - 14, 27)]); po = box(c, x - 12, 27, x - 11, 45) | box(c, x + 8, 27, x + 9, 45); m = bd | ro | po; c.put(outline_mask(m), K['ink']); c.put(m, hexc('#6b4128')); c.put(ro, KG['crim2']); c.put(ro & ((np.floor((c.x - x + 40) / 5) % 2) < 1), hexc('#d8c8a4')); c.put(bd & (c.y < 46), hexc('#a86a3c'))
    for wx in (x - 7, x + 5):
        w = c.disc(wx, 54, 4.4); c.put(outline_mask(w), K['ink']); c.put(w, hexc('#8a5636')); c.put(c.disc(wx, 54, 2.8), hexc('#2a1a14')); c.put(c.line(wx - math.cos(wr) * 3, 54 - math.sin(wr) * 3, wx + math.cos(wr) * 3, 54 + math.sin(wr) * 3) | c.line(wx + math.sin(wr) * 3, 54 - math.cos(wr) * 3, wx - math.sin(wr) * 3, 54 + math.cos(wr) * 3), hexc('#c48a52'))
    fo = box(c, x - 9, 37, x + 4, 44); c.put(fo, STONE[0]); c.put(c.disc(x - 3, 42, 3.4), FIRE[1]); g.add(c.disc(x - 3, 42, 3.4), LG['ember'], 1.2); flame(c, g, x - 3, 43, 9, 4, t, 0.1)
    n = sum(f >= h for h in hits) if f < 22 else 0; cx, cy = 43, 37 + (2 if hit == 0 and f < 20 else 0)
    for i in (2, 1):
        card(c, g, cx + i * 16, 39, ('attack', 'skill', 'power')[i], 1.15)
    lv = [0.15, 0.45, 0.75, 1.0][n]; card(c, g, cx, cy, 'attack', 1.3 + 0.07 * n + 0.12 * (hit == 0), frame=(None, HOT[1], HOT[0], K['white'])[n] if n else None, lit=lv, f=f)
    for k in range(n):
        gold_star(c, g, cx - 6 + k * 6, 19, 2.9 + 1.5 * pop_of(f, hits[k]))
    if f < 21 and f >= 4:                                              # the hammer
        nh = min([h for h in hits if h >= f] or [99]); d = nh - f; an = -0.5 if hit in (0,) else -1.9 if d > 1 else -1.3; hx, hy = cx - 13, 24; ex, ey = hx + math.cos(an + 0.9) * 12, hy + math.sin(an + 0.9) * 12; l = dilate(c.line(hx, hy, ex, ey)); hd = c.disc(ex, ey, 4) & (np.abs((c.x - ex) * math.cos(an + 0.9) + (c.y - ey) * math.sin(an + 0.9)) < 3); c.put(outline_mask(l | hd), K['ink']); c.put(l, hexc('#8a5636')); c.put(hd, K['steel2']); c.put(hd & (c.x + c.y < ex + ey), K['steel4'])
    for i, h in enumerate(hits):
        burst(c, g, f, h, cx - 2, 27, HOT, LG['gold'], 9461 + i, arm=9 + 4 * i, count=12, reach=10 + 4 * i, gravity=0.14)
    finish(c, g, t, 9466, HOT[1], FIRE[1], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Ascensión
def ascension_frame(f):
    t = f / FRAMES; c, g = blank(); mountain_top(c, g, t); up = 11
    for i in range(3):
        x = 16 + i * 28; m = (np.abs(c.x - x) <= 9) & (((c.x + c.y) % 2) < 1); k = 0.35 + 0.25 * math.sin(t * 2 * math.pi + i); c.put(m, HOT[1], k * 0.55); g.add(np.abs(c.x - x) <= 9, LG['gold'], 0.18 * k)
        for q in range(4):
            y = (60 - ((t * 2 + q / 4.0 + i * 0.13) % 1) * 64); l = c.line(x - 4 + q * 3, y, x - 4 + q * 3, y + 4); c.put(l, HOT[0], 0.8); g.add(l, LG['gold'], 0.8)
        b = up + i; a = f - b; kinds = ('attack', 'skill', 'power'); y0 = lerp(48, 31, ease_in_out(min(1.0, max(0.0, (f - 2 - i) / 8.0))))
        if a < 0:
            card(c, g, x, y0, kinds[i], 1.35, w=1.0 if a < -2 else math.cos((a + 3) / 3.0 * math.pi / 2), f=f)
            for s in range(1 + i):
                gold_star(c, g, x - 3 * i + s * 6, y0 - 16, 2.8)
        else:
            al = 1.0 if f < 21 else (24 - f) / 3.0; y1 = 31 - 1.5 * math.sin(a * 0.4); card(c, g, x, y1, kinds[(i + 1) % 3], 1.55, w=min(1.0, (a + 0.6) / 3.0), a=al, lit=0.5, frame=HOT[1] if i == 2 else None, f=f)
            for s in range(2 + i):
                gold_star(c, g, x - 3 * (i + 1) + s * 6, y1 - 18, 2.9 + 2.2 * (pop_of(f, b + 1) if s == 1 + i else 0), al)
            burst(c, g, f, b, x, 31, HOT, LG['gold'], 9471 + i, arm=15, count=13, reach=16)
    finish(c, g, t, 9475, GOLD[0], VIO[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- La Quimera
def la_quimera_frame(f):
    t = f / FRAMES; c, g = blank(); dark_wood(c, g, t); hit = 9; a = f - hit; gp = 0.35 + 0.1 * math.sin(t * 4 * math.pi) if f < 5 else lerp(0.4, 1.2, (f - 5) / 3.0) if f < hit else 0.0 if f < 17 else 0.35 * (f - 16) / 7.0; ch = 0.12 * math.sin(a * 1.6) if 0 <= a < 7 else 0; TAWNY = (hexc('#f0b45c'), hexc('#b8702c'), hexc('#6a3416')); GOAT = (hexc('#e8e0f0'), hexc('#a498bc'), hexc('#5c5078')); SNAKE = (hexc('#c8f08a'), hexc('#5aa83a'), hexc('#24582a'))
    for k in range(26):                                                # the tail is a snake
        u = k / 25.0; x = 9 + 11 * math.sin(u * 4.2 + t * 2 * math.pi) * (0.3 + u * 0.7) + 6 * u; y = 60 - 48 * u; m = c.disc(x, y, 3.2 - 0.8 * u); c.put(dilate(m) & ~m, K['ink']); c.put(m, SNAKE[1]); c.put(c.disc(x - 1, y - 1, 1.2), SNAKE[0])
    hd = c.disc(x + 2, y, 4.2) | c.disc(x + 5, y + 0.5, 3); c.put(outline_mask(hd), K['ink']); c.put(hd, SNAKE[1]); c.put(hd & (c.y < y - 1), SNAKE[0]); e = c.pixel(x + 4, y - 1.4); c.put(e, HOT[1]); g.add(e, LG['gold'], 2.0)
    gx, gy = 29, 17; gm = c.poly([(gx - 5, gy + 14), (gx - 5, gy - 2), (gx, gy - 6), (gx + 6, gy - 4), (gx + 13, gy + 4), (gx + 12, gy + 8), (gx + 5, gy + 7), (gx + 6, gy + 16)]); ho = np.zeros((AH, AW), bool)
    for k in range(12):
        an = -0.6 - k * 0.24; ho |= c.disc(gx - 3 + math.cos(an) * (9 - k * 0.2) - 4, gy - 4 + math.sin(an) * 9, 1.8 - k * 0.09)
    c.put(outline_mask(gm | ho), K['ink']); c.put(gm, GOAT[1]); c.put(gm & ~shift(gm, 1, 2), GOAT[0]); c.put(ho, hexc('#c8a878')); c.put(ho & ~shift(ho, 1, 1), hexc('#fff0d0')); e = c.pixel(gx + 5, gy - 0.5) | c.pixel(gx + 6, gy - 0.5); c.put(e, KG['crim5']); g.add(e, LW['crimson'], 2.0)
    lx, ly = 44.0, 42.0; mane = c.disc(lx - 8, ly, 15.5); sway = 0.05 * math.sin(t * 4 * math.pi)
    for k in range(13):
        an = 0.75 + k * 0.42 + sway; r0 = 22 if k % 2 == 0 else 19; mane |= c.poly([(lx - 8 + math.cos(an) * r0, ly + math.sin(an) * r0), (lx - 8 + math.cos(an + 0.32) * 14, ly + math.sin(an + 0.32) * 14), (lx - 8 + math.cos(an - 0.32) * 14, ly + math.sin(an - 0.32) * 14)])
    dm = np.hypot(c.x - lx + 8, c.y - ly); am = np.arctan2(c.y - ly, c.x - lx + 8); c.put(outline_mask(mane), K['ink']); c.put(mane, hexc('#8a3418')); c.put(mane & (((am * 6.2 + dm * 0.12) % 1.3) < 0.45), hexc('#c8602a')); c.put(mane & (dm > 13) & (c.y > ly + 4), hexc('#5a2012')); wolf(c, g, lx + 2, ly + 1 + ch * 6, 1.3, max(0.0, gp + ch), TAWNY, HOT[0], LG['gold'], 1.1, bare=True)
    if f < hit:
        q = ease_in_out(max(0.0, (f - 3) / 6.0)) if f > 3 else 0.0; card(c, g, lerp(78, 60, q), lerp(24, 43, q), 'attack', 1.25 - 0.25 * q, ang=0.2 + q * 1.0, lit=0.4, f=f)
    if 1 <= a < 13:                                                    # what the card did, now on its brow
        k = min(1.0, a / 3.0); al = 1.0 if a < 10 else (13 - a) / 3.0; sw = c.line(62, 22, 70, 10) | c.line(63, 23, 71, 11) | c.line(60, 17, 67, 22); c.put(dilate(sw) & ~sw, K['ink'], al); c.put(sw, KG['crim5'] if a > 3 else K['white'], al * k); g.add(sw, LW['crimson'], 1.6 * al * k); ring(c, g, 66, 16, 9 + a * 0.4, HOT[1], LG['gold'], al * 0.8)
    burst(c, g, f, hit, 60, 43, CRIM, LW['crimson'], 9481, arm=16, count=18, reach=17); finish(c, g, t, 9482, GOLD[0], KG['crim4'], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Colada de Acero
def great_blade(c, g, x, y, ang, s=1.0, hot=0.0, cut=None, a=1.0):
    """La Devastadora: a slab of a sword; (x, y) = its guard; hot 0..1 = how red it still is; cut = local u beyond which it is hidden."""
    co, si = math.cos(ang), math.sin(ang); u, v = ((c.x - x) * co + (c.y - y) * si) / s, (-(c.x - x) * si + (c.y - y) * co) / s; b = (u >= 1) & (u <= 42) & (np.abs(v) <= 5.6 * np.clip((43 - u) / 7.0, 0, 1)); nk = (u > 9) & (u < 13) & (np.abs(v) > 4.2); b &= ~nk; gd = (np.abs(u) <= 1.8) & (np.abs(v) <= 9); gr = (u >= -11) & (u < -1) & (np.abs(v) <= 1.7); po = np.hypot(u + 12.5, v) <= 2.7; m = b | gd | gr | po
    if cut is not None:
        m &= u <= cut; b &= u <= cut
    c.put(outline_mask(m), K['ink'], a); c.put(gd | po, GOLD[1], a); c.put((gd | po) & (v < 0), GOLD[0], a); c.put(gr, KG['crim2'], a); c.put(b, K['steel1'], a); c.put(b & (v < -1.4), K['steel3'], a); c.put(b & (np.abs(v) < 1.3), K['steel0'], a); c.put(b & ((np.abs(v) > 4.4) | (u > 38)), K['white'], a); fu = b & (np.abs(v) < 0.8) & (((u % 6) < 3.4)); c.put(fu, KG['crim5'], a); g.add(fu, LW['crimson'], 1.0 * a)
    if hot > 0.02:
        h = b & (((c.x * 3 + c.y * 5) % 8) / 8.0 < hot * 1.2); c.put(h, FIRE[1], a); c.put(h & (v < 0) & (hot > 0.5), HOT[0], a); g.add(b, LG['ember'], 1.1 * hot * a)
    return m


def colada_de_acero_frame(f):
    t = f / FRAMES; c, g = blank(); smithy(c, g, t); x, y = 21.0, 23.0; ti = 0.0 if f < 9 else ease_in_out(min(1.0, (f - 9) / 3.0)) if f < 18 else max(0.0, 1 - (f - 18) / 4.0); an = ti * 0.85
    for i in range(4):                                                 # the whole hand goes in
        a = f - i * 2
        if 0 <= a <= 3:
            u = a / 3.0; card(c, g, lerp(12 + i * 6, x, u), lerp(-10, y - 6, u * u), ('attack', 'skill', 'attack', 'power')[i], 0.95, ang=0.3 - i * 0.2 + u, f=f)
        burst(c, g, f, i * 2 + 3, x, y - 7, HOT, LG['ember'], 9491 + i, arm=6, count=8, reach=7, gravity=0.12)
    co, si = math.cos(an), math.sin(an); lx, ly = (c.x - x) * co + (c.y - y) * si, -(c.x - x) * si + (c.y - y) * co; po = (ly >= -9) & (ly <= 9) & (np.abs(lx) <= 12 - np.clip(ly, 0, 9) * 0.45) & ~((ly > 6) & (np.abs(lx) > 7)); ri = (np.abs(ly + 9) <= 1.6) & (np.abs(lx) <= 13.4); lip = c.poly([(x + (11) * co + 9 * si, y + 11 * si - 9 * co), (x + 17 * co + 10 * si, y + 17 * si - 10 * co), (x + 11 * co + 5 * si, y + 11 * si - 5 * co)]); m = po | ri | lip; c.put(outline_mask(m), K['ink']); c.put(m, STONE[1]); c.put(m & (lx < -4), STONE[2]); c.put(ri, STONE[3]); mt = (np.abs(ly + 9.2) <= 1.1) & (np.abs(lx) <= 11); c.put(mt, HOT[1]); g.add(mt, LG['ember'], 1.8)
    mold = c.poly([(26, 46), (86, 46), (86, 61), (26, 61)]); c.put(outline_mask(mold), K['ink']); c.put(mold, hexc('#4a3a34')); c.put(mold & (c.y < 47), hexc('#7a6254')); c.put(mold & (((c.x * 3 + c.y * 7) % 11) < 1), hexc('#32261f')); fill = 0.0 if f < 11 else min(1.0, (f - 11) / 6.0); c2, g2 = blank(); sh = great_blade(c2, g2, 43, 53.5, 0.0, 0.93, 1.0); c.put(sh, hexc('#1a1210'))
    if fill > 0 and f < 23:
        cl = max(0.0, 1 - (f - 17) / 5.0) if f > 17 else 1.0; great_blade(c, g, 43, 53.5, 0.0, 0.93, cl, cut=-15 + 58 * fill)
    if 11 <= f < 18:
        sx, sy = x + 15 * co + 10 * si, y + 15 * si - 10 * co; w = 1.6 + 0.5 * math.sin(f * 2); m = (np.abs(c.x - (sx + 1 + (c.y - sy) * 0.06)) <= w) & (c.y >= sy) & (c.y <= 52); c.put(dilate(m) & ~m, FIRE[2]); c.put(m, HOT[1]); c.put(m & (np.abs(c.x - sx - 1) < 0.9), HOT[0]); g.add(m, LG['ember'], 1.6); sparks(c, g, f, f - f % 2, sx + 2, 51, 9498 + f, 7, (0.6, 1.8), 4, HOT, LG['ember'], gravity=0.1)
    burst(c, g, f, 18, 62, 53, HOT, LG['gold'], 9499, arm=22, count=18, reach=20); finish(c, g, t, 9500, FIRE[0], GOLD[0], LG['ember']); return c, g


# ---------------------------------------------------------------------------------------- La Devastadora
def la_devastadora_frame(f):
    t = f / FRAMES; c, g = blank(); mountain_top(c, g, t); hit = 9; a = f - hit; gr = box(c, 0, 54, AW, 63); c.put(gr, hexc('#2a2030')); c.put(box(c, 0, 54, AW, 54), hexc('#5a4a66')); fx, fy = 62.0, 44.0; foe_sigil(c, g, fx, fy, t, r=9.5, hit=a)
    if 0 <= a < 13:                                                    # the ground splits
        k = min(1.0, (a + 1) / 3.0) * (1.0 if a < 9 else (13 - a) / 4.0)
        for sg in (-1, 1):
            px, py = fx, 55
            for j in range(5):
                nx, ny = px + sg * 7, 56 + (j * 5 + 2) % 6
                if j / 5.0 < k:
                    l = dilate(c.line(px, py, nx, ny)); c.put(l, K['ink']); c.put(c.line(px, py, nx, ny), HOT[1]); g.add(l, LG['ember'], 1.0)
                px, py = nx, ny
    if a < -2:
        ang, gx, gy = -1.45 - 0.1 * math.sin(f), 27, 47
    elif a < 0:
        ang, gx, gy = -1.9, 24, 45
    elif a < 13:
        ang, gx, gy = 0.42, 27, 30
        if a >= 9:
            q = (a - 9) / 5.0; ang, gx, gy = lerp(0.42, -1.45, ease_in_out(q)), 27, lerp(30, 47, q)
    else:
        ang, gx, gy = -1.45, 27, 47
    if 0 <= a <= 4:
        for k in range(22):
            q = k / 21.0; an = lerp(-1.9, 0.42, q); r = 40; m = c.disc(gx + math.cos(an) * r, gy + 4 + math.sin(an) * r, 1 + 5.5 * q); c.put(m, KG['crim4'] if q < 0.7 else HOT[1], (1 - a / 5.0) * q); g.add(m, LW['crimson'], 0.5 * (1 - a / 5.0) * q)
    great_blade(c, g, gx, gy, ang, 1.02, 0.35 + 0.15 * math.sin(t * 4 * math.pi) + 0.5 * (0 <= a < 3)); burst(c, g, f, hit, fx, fy, HOT, LG['gold'], 9511, arm=30, count=34, reach=32, gravity=0.12); shake(c, g, 0, 2 if a == 0 else -1 if a == 1 else 1 if a == 2 else 0); finish(c, g, t, 9512, KG['crim4'], GOLD[0], LW['crimson']); return c, g


# ---------------------------------------------------------------------------------------- Dos en Una
def dos_en_una_frame(f):
    t = f / FRAMES; c, g = blank(); lantern_alley(c, g, t); hit = 9; a = f - hit; x, y = 44.0, 32.0
    if a < 0 or f >= 21:
        u = ease_in_out(min(1.0, max(0.0, (f - 2) / 7.0))) if a < 0 else 1 - ease_out((f - 20) / 4.0); al = 1.0 if a < 0 else (f - 20) / 4.0
        for sg in (-1, 1):
            card(c, g, x + sg * lerp(23, 2, u), y, 'attack', 1.55, ang=sg * lerp(0.16, 0.0, u), a=al, lit=0.2 + 0.5 * u, f=f)
        l = (np.abs(c.y - y) < 1) & (np.abs(c.x - x) < lerp(23, 2, u)); g.add(l, L['violet'], 0.6)
    if 0 <= a < 14:
        al = 1.0 if a < 11 else (14 - a) / 3.0; s = 1.55 + 0.85 * min(1.1, grow(a + 1, 4)); card(c, g, x, y, 'attack', s, a=al, lit=0.7, frame=HOT[1], f=f); q = a / 11.0; ring(c, g, x, y, 24 + 3 * math.sin(a * 0.6), HOT[1], LG['gold'], 0.6 * al, 0.7)
        if a >= 3:
            number(c, g, 'x3', x + 28, 14, 2, 0.6 + pop_of(f, hit + 3), None, al)
    burst(c, g, f, hit, x, y, HOT, LG['gold'], 9521, arm=30, count=30, reach=32); finish(c, g, t, 9522, VIO[0], GOLD[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Ficha de Dominó
def ficha_de_domino_frame(f):
    t = f / FRAMES; c, g = blank(); night(c, g, t, '#120b1e', '#221436', '#33204a', '#3c2a1e', 47); n = 7; hit = 13; pips = (1, 2, 3, 4, 5, 6, 6)
    for i in range(n - 1, -1, -1):
        b = 3 + i * 1.5; a = f - b; fall = min(1.0, max(0.0, a / 2.5)) ** 1.6; up = 0.0 if f < 19 else min(1.0, (f - 19) / 4.0); fall *= 1 - ease_in_out(up); mx = 1.05 if i < n - 1 else 1.45; an = fall * mx; x = 10 + i * 10.5; base = 54; co, si = math.cos(an), math.sin(an); lx, ly = (c.x - x) * co + (c.y - base) * si, -(c.x - x) * si + (c.y - base) * co; h = 25; m = (lx >= -6.5) & (lx <= 0) & (ly <= 0) & (ly >= -h); sd = (lx > 0) & (lx <= 2.4) & (ly <= 0) & (ly >= -h); c.put(outline_mask(m | sd), K['ink']); c.put(m, hexc('#f6f0e0')); c.put(m & (lx < -5.4), K['white']); c.put(sd, hexc('#a89878')); c.put(m & (np.abs(ly + h / 2.0) < 0.6), hexc('#8a7a5e'))
        for k, half in ((pips[i], -h * 0.75), (pips[i - 1] if i else 0, -h * 0.25)):
            for px, py in {0: (), 1: ((0, 0),), 2: ((-1.5, -2.4), (1.5, 2.4)), 3: ((-1.6, -3), (0, 0), (1.6, 3)), 4: ((-1.6, -2.4), (1.6, -2.4), (-1.6, 2.4), (1.6, 2.4)), 5: ((-1.6, -3), (1.6, -3), (0, 0), (-1.6, 3), (1.6, 3)), 6: ((-1.6, -3.2), (1.6, -3.2), (-1.6, 0), (1.6, 0), (-1.6, 3.2), (1.6, 3.2))}[k]:
                c.put(np.hypot(lx + 3.2 - px, ly - half - py) <= 0.85, KG['crim3'])
    foe_sigil(c, g, 77, 17, t, r=8.0, hit=f - hit - 1)
    if 0 <= f - hit <= 1:
        beam(c, g, 80, 46, 77, 24, HOT[:3], LG['gold'], 1.0, 1)
    burst(c, g, f, hit + 1, 77, 17, HOT, LG['gold'], 9531, arm=16, count=16, reach=16); burst(c, g, f, hit, 82, 52, HOT, LG['gold'], 9532, arm=8, count=10, reach=10); sparks(c, g, f, 2, 5, 32, 9533, 5, (0.5, 1.4), 4, HOT, LG['gold']); finish(c, g, t, 9534, GOLD[0], VIO[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Plancha de Imprenta
def plancha_de_imprenta_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); hits = (4, 10, 16); x = 25.0; dn = 0.0
    for h in hits:
        d = f - h; dn = max(dn, {-2: 0.35, -1: 0.8, 0: 1.0, 1: 1.0, 2: 0.6, 3: 0.25}.get(d, 0.0))
    fr = box(c, x - 21, 6, x - 17, 57) | box(c, x + 17, 6, x + 21, 57) | box(c, x - 22, 4, x + 22, 10) | box(c, x - 23, 54, x + 23, 60); c.put(outline_mask(fr), K['ink']); c.put(fr, hexc('#6b4128')); c.put(fr & ~shift(fr, 1, 1), hexc('#a86a3c')); y = 20 + 15 * dn; sc = box(c, x - 2, 10, x + 2, y - 3); c.put(outline_mask(sc), K['ink']); c.put(sc, K['steel2']); c.put(sc & (((c.y + int(dn * 6)) % 3) < 1), K['steel0']); pl = box(c, x - 15, y - 3, x + 15, y + 3); c.put(outline_mask(pl), K['ink']); c.put(pl, K['steel1']); c.put(pl & (c.y < y - 1), K['steel3']); c.put(box(c, x - 13, y + 3, x + 13, y + 4), VIO[2]); bar = dilate(c.line(x - 13 * math.cos(dn * 2.4), 14 - 3 * math.sin(dn * 2.4), x + 13 * math.cos(dn * 2.4), 14 + 3 * math.sin(dn * 2.4))); c.put(outline_mask(bar), K['ink']); c.put(bar, GOLD[1])
    bd = box(c, x - 16, 47, x + 16, 53); c.put(outline_mask(bd), K['ink']); c.put(bd, STONE[2]); c.put(bd & (c.y < 48), STONE[3]); cd = box(c, x - 9, 40, x + 9, 46); c.put(outline_mask(cd), K['ink']); c.put(cd, GOLD[1]); c.put(erode(cd), KG['crim3'])
    slots = ((57, 19), (75, 31), (59, 47))
    for i, h in enumerate(hits):                                       # one copy for each turn of the screw
        a = f - h - 1
        if a >= 0 and f < 23:
            u = ease_out(min(1.0, a / 4.0)); sx, sy = slots[i]; card(c, g, lerp(x + 16, sx, u), lerp(43, sy, u) - 6 * math.sin(u * math.pi), 'attack', 1.05, ang=(1 - u) * 1.4 + (-0.12, 0.14, 0.06)[i], false=1.0, lit=0.3, f=f)
        burst(c, g, f, h, x, 43, VIO, L['violet'], 9541 + i, arm=10, count=10, reach=13)
    shake(c, g, 0, 1 if f in hits else 0); finish(c, g, t, 9545, VIO[0], GOLD[0], L['violet']); return c, g


# ---------------------------------------------------------------------------------------- Certificado de Autenticidad
def certificado_frame(f):
    t = f / FRAMES; c, g = blank(); attic(c, g, t); x, y = 41.0, 32.0; hit = 9; a = f - hit; k = 1.0 if a < 1 else max(0.0, 1 - (a - 1) / 5.0) if f < 21 else (f - 20) / 4.0; tr = f < hit + 6
    pa = box(c, 6, 4, 77, 61); c.put(outline_mask(pa), K['ink']); c.put(pa, hexc('#e8d8b0')); c.put(pa & ~erode(erode(pa)), hexc('#c0a070')); c.put(erode(erode(erode(pa))) & ~erode(erode(erode(erode(pa)))), GOLD[2])
    for r in range(4):
        c.put(box(c, 58, 13 + r * 5, 72 - (r * 3) % 5, 13 + r * 5), hexc('#a08058'))
    card(c, g, 31, y, 'skill', 2.45, false=k if k > 0.02 else 0.0, lit=0.3 + 0.5 * (1 - k), frame=HOT[1] if k <= 0.02 else None, f=f); sx, sy = 63.0, 44.0
    if a >= 1 and f < 22:
        w = np.hypot(c.x - sx, c.y - sy) <= 9.5 + 0.9 * np.sin(np.arctan2(c.y - sy, c.x - sx) * 7); rb = c.poly([(sx - 6, sy + 6), (sx - 1, sy + 8), (sx - 4, sy + 17), (sx - 9, sy + 15)]) | c.poly([(sx + 6, sy + 6), (sx + 1, sy + 8), (sx + 4, sy + 17), (sx + 9, sy + 15)]); c.put(outline_mask(w | rb), K['ink']); c.put(rb, KG['crim2']); c.put(w, KG['crim3']); c.put(w & ~shift(w, 1, 1), KG['crim5']); gold_star(c, g, sx, sy, 5.5 + 2.5 * pop_of(f, hit + 1)); g.add(w, LW['crimson'], 0.3)
    if a <= 3 and f >= 2:                                              # the stamp
        d = lerp(-40, 0, min(1.0, max(0.0, (f - 4) / 5.0)) ** 2) if a <= 0 else -(a) * 9; h = box(c, sx - 8, sy - 7 + d, sx + 8, sy - 2 + d) | c.poly([(sx - 3, sy - 7 + d), (sx + 3, sy - 7 + d), (sx + 2, sy - 16 + d), (sx - 2, sy - 16 + d)]) | c.disc(sx, sy - 19 + d, 4.6); c.put(outline_mask(h), K['ink']); c.put(h, hexc('#8a5636')); c.put(h & ~shift(h, 1, 1), hexc('#d89a5c')); c.put(box(c, sx - 8, sy - 3 + d, sx + 8, sy - 2 + d), GOLD[1])
    burst(c, g, f, hit, sx, sy, HOT, LG['gold'], 9551, arm=20, count=18, reach=20); burst(c, g, f, hit + 6, 31, y, HOT, LG['gold'], 9552, arm=22, count=18, reach=24); shake(c, g, 0, 1 if f == hit else 0); finish(c, g, t, 9553, GOLD[0], VIO[0], LG['gold']); return c, g


# ---------------------------------------------------------------------------------------- Filo de las Profundidades
def filo_de_las_profundidades_frame(f):
    t = f / FRAMES; c, g = blank(); ABY = (hexc('#8ff0e0'), hexc('#2fb8b0'), hexc('#0f5a68')); LA = np.array([0.3, 1.0, 0.9, 1]); sc = (f / 24.0) * 48
    c.put(c.y >= 0, hexc('#050912'))
    for sg in (-1, 1):                                                 # the walls of the well, going up as it falls
        w = (c.x < 19) if sg < 0 else (c.x > 68); row = np.floor((c.y + sc) / 8.0); col = np.floor((c.x + (row % 2) * 5) / 10.0); c.put(w, hexc('#1c2a3c')); c.put(w & (((c.y + sc) % 8) < 1), hexc('#0a121e')); c.put(w & (((c.x + (row % 2) * 5) % 10) < 1), hexc('#0a121e')); c.put(w & (((row * 7 + col * 3) % 5) < 1) & (((c.y + sc) % 8) >= 1), hexc('#2a4058')); e = (np.abs(c.x - (18 if sg < 0 else 69)) < 1); c.put(e, hexc('#4a6a88'))
    for k in range(3):                                                 # one lamp each floor
        y = ((k * 24 - sc) % 72) - 4
        for lx in (14, 73):
            m = c.disc(lx, y, 2.4); c.put(outline_mask(m), K['ink']); c.put(m, ABY[1]); c.put(c.disc(lx, y, 1), ABY[0]); g.add(m, LA, 1.2)
        l = (np.abs(c.y - y) < 0.7) & (c.x > 19) & (c.x < 68) & (((c.x) % 4) < 2); c.put(l, ABY[2]); g.add(l, LA, 0.4)
    for k in range(10):
        x = 22 + (k * 17) % 44; y = (k * 23 - sc * (3 if k % 2 else 4)) % 70 - 3; l = c.line(x, y, x, y + 5); c.put(l, hexc('#5a88a8'), 0.8)
    a1, a2 = 7, 19; n = 1 if f < a1 else 2 if f < a2 else 3; ln = {1: 19, 2: 28, 3: 40}[n]; pp = max(pop_of(f, a1, 4), pop_of(f, a2, 4)); ln = ln if f < 22 else lerp(40, 19, (f - 21) / 3.0); x = 44.0 + 0.6 * math.sin(f * 1.9); y0 = 15.0; w = 3.0 + (ln - 19) * 0.09; b = (c.y >= y0) & (c.y <= y0 + ln) & (np.abs(c.x - x) <= w * np.clip((y0 + ln - c.y) / 7.0, 0, 1)); gd = (np.abs(c.y - y0 + 1) <= 1.3) & (np.abs(c.x - x) <= 7 + (ln - 19) * 0.12); gr = (c.y >= y0 - 11) & (c.y < y0 - 1) & (np.abs(c.x - x) <= 1.4); po = c.disc(x, y0 - 12, 2.4); m = b | gd | gr | po; c.put(outline_mask(m), K['ink']); c.put(b, ABY[1]); c.put(b & (c.x < x), ABY[0]); c.put(b & (np.abs(c.x - x) < 0.8), K['white']); c.put(gd | po, K['steel2']); c.put((gd | po) & (c.x < x), K['steel4']); c.put(gr, hexc('#1a3a4a')); g.add(b, LA, 0.6 + 1.2 * pp)
    for k, h in enumerate((a1, a2)):
        burst(c, g, f, h, x, y0 + ln * 0.6, ABY, LA, 9561 + k, arm=16 + 6 * k, count=14, reach=18 + 6 * k)
    if pp > 0:
        number(c, g, 'x2', 31, 46, 2, 0.6, (ABY[0], ABY[1], ABY[2], K['ink']), min(1.0, pp * 2))
    finish(c, g, t, 9565, ABY[0], K['steel3'], LA); return c, g


ILLUSTRATIONS = {n[:-6]: v for n, v in list(globals().items()) if n.endswith('_frame') and callable(v) and v.__module__ == __name__}


def render(card_id):
    frames = [ILLUSTRATIONS[card_id](f) for f in range(FRAMES)]
    return [b for b, _ in frames], [gl for _, gl in frames]
