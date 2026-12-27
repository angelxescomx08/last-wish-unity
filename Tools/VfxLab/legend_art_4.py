"""Animated pixel-art illustrations for the third lot of cards, fourth part: the Rogue's (Domain LegendContent; 88x64, 24 frames at 12 fps, seamless loop). The words of the drawings are in legend_kit.py."""
import math

from legend_kit import Gallery, room, lerp, ease_out, PAL, light
from rogue_art import K
from rogue_pool_art import dagger
from rogue_pool_art_5 import cloak_ball
from combo_art_3 import face_coin
from strategy_art_5 import dirk
from breaker_art_4 import clover, little_skull
from breaker_art_5 import relic
from synergy_art import bubbles

art = Gallery(); CARDS, render = art.CARDS, art.render

GLOVE = 'P purple 8,28 7,18 10,15 10,5 13,5 13,14 15,14 15,3 18,3 18,14 20,14 20,5 23,5 23,20 20,28; L purple 8,20 4,15 1.4; r gold 8,26 20,28; l pink 11.4,6 11.4,14 .4; l pink 16.4,4 16.4,14 .4; l pink 21.4,6 21.4,13 .4'
SIDE = 'P purple 0,11 13,10 20,12 20,21 12,24 0,23; L purple 13,13 25,12 1.5; L purple 14,17 26,17 1.5; L purple 13,21 24,22 1.5; L purple 9,11 15,5 1.4; r gold 0,10 3,24; l pink 4,12 12,12 .4'
DIRK = 'P steel 14.5,-6 16,-10 17.5,-6 18,12 14,12; l white 15.4,-5 15.4,11 .4; P gold 10,12 22,12 21,15 11,15; L dark 16,16 16,23 1.4; E purple 16,25 1.8'
BAG = 'P wine 6,12 26,12 30,26 24,32 8,32 2,26; P wine 8,5 24,5 22,12 10,12; L gold 8,12 24,12 1.1; p red 6,17 12,15 10,28 6,26; e gold 16,22 2.4'
GOLDC = 'E gold 16,16 9; e yellow 16,16 6.4; l orange 16,11 16,21 1.1; e white 12,12 1.4'
SNAKE_HEAD = 'P green 6,14 10,6 20,5 28,11 29,16 20,20 9,20; p lime 10,8 19,7 24,10 12,12; e yellow 20,10 2; l ink 20,8.6 20,11.4 .5; e ink 27,13 .7'


@art('r_dedos_agiles', 'tavern', 11, 'gold', 'purple')
def _(s):
    s.put(SIDE, 30, 40, 1.7, -0.08); p = (s.f % 24) / 24.0; i = min(3, int(p * 4)); q = p * 4 - i; xs = (39, 46, 53, 60, 39); x0, x1 = xs[i], xs[i + 1]; x = lerp(x0, x1, q); y = 30 - math.sin(q * math.pi) * (9 if i < 3 else 22); s.put(GOLDC, x, y, 0.62, 0, w=math.cos(q * 2 * math.pi) if abs(math.cos(q * 2 * math.pi)) > 0.15 else 0.15, glow='gold', gain=0.5)
    for h in (6, 12, 18): s.hit(h, xs[h // 6], 29, 'gold', 8, 6, 10, h)
    s.ward(74, 26, 11, s.hold(7, 10, 19, 22)); s.card(74, 49, 'skill', 0.85 * s.hold(13, 16, 20, 23), 0.12)


@art('r_navajazo', 'back_street', 10, 'steel', 'red')
def _(s):
    h = 9; o = s.go(2, 5, ease_out) * (1 - s.go(20, 23)); k = s.go(6, h + 1) * (1 - s.go(14, 20)); s.foe(70, 30, h, 12, r=9); x, y = 24 + 26 * k, 38 - 8 * k; a = -0.5 + 0.9 * k
    s.put('P steel 14,12 14,-7 18,-3 18,12; l white 15,-5 15,11 .5; e iron 16,13 1.6', x, y, 1.15, a + (1 - o) * 2.9, glow='steel', gain=0.2); s.put('P red 12.6,11 19.4,11 19.4,29 12.6,29; l orange 14,13 14,27 .5; r gold 13,11 19,12; r gold 13,28 19,29; e gold 16,20 1.4', x, y, 1.15, a); s.hit(5, x, y - 12, 'white', 8, 6, 10)
    s.slash(h, 68, 30, -0.75, 24, 3.6, 'steel', 5); s.slash(12, 70, 30, 0.7, 24, 3.6, 'red', 5); s.hit(h, 68, 30, 'steel', 17, 16, 18, 1, 1); s.hit(12, 70, 30, 'red', 19, 18, 22, 2, 2)


@art('r_patada_baja', 'arena', 11, 'orange', 'purple')
def _(s):
    h = 9; k = s.go(5, h + 1) * (1 - s.go(15, 22)); b = s.hold(1, 4, 5, 7); a = 1.35 - 0.5 * b
    s.put('P purple 11,-14 21,-14 21,8 11,8; P choc 10,6 22,6 22,20 31,25 32,31 10,31; r gold 10,8 22,10; r gold 10,14 22,15; r iron 9,30 32,32', lerp(4, 36, k) - 5 * b, 40 + 4 * k, 1.15, -1.0 - 0.15 * k + 0.35 * b, w=1)
    for i in range(3): s.slash(h - 1 + i, 48 + i * 11, 54, -0.05, 24, 2.6, 'orange', 5)
    for i, x in enumerate((50, 64, 78)): d = s.hold(h + i, h + 2 + i, 19, 23); s.foe(x, 36 + 9 * d, h + i, r=6); s.hit(h + i, x, 48, 'orange', 12, 10, 14, i, i == 1); s.put('P purple 9,8 23,8 16,22', x, 26 + 3 * d, 0.36 * d, glow='purple')
    s.smoke(h, 40, 56, 5, 7, 0.9, 6, 1); s.smoke(h + 2, 66, 56, 5, 7, 0.9, 6, 2)


@art('r_voltereta', 'belfry', 11, 'cyan', 'green')
def _(s):
    u = s.f / 24.0; x = 14 + 60 * s.go(3, 15) - 60 * s.go(19, 24); y = 46 - 30 * math.sin(math.pi * s.go(3, 15)); s.shadow(x, 58, 9)
    for i in range(9): q = i / 8.0; s.put('e purple 16,16 5', 14 + 60 * q, 46 - 30 * math.sin(math.pi * q), 0.35, a=0.8 * s.hold(3 + q * 12, 4 + q * 12, 7 + q * 12, 12 + q * 12), glow='purple')
    cloak_ball(s.c, s.g, x, y, 9, -s.f * 0.95 if 3 <= s.f < 16 else 0); u = (s.f - 4) / 5.0; 0 <= u <= 1 and s.trail(94, 34, -6, 44, u, 'red', 7, 2.4); s.ward(x, y, 17, s.hold(6, 9, 16, 19)); s.hit(15, 74, 48, 'cyan', 12, 10, 16); s.smoke(3, 14, 55, 4, 6, 0.8, 5, 1); s.smoke(15, 74, 55, 4, 6, 0.8, 5, 2); s.up(15, 74, 36, 'green', 3, 7)


@art('r_veneno_dulce', 'apothecary', 12, 'tox', 'pink')
def _(s):
    h = 11; s.put('P pink 7,20 25,20 22,31 10,31; l purple 11,21 12,30 .6; l purple 16,21 16,30 .6; l purple 21,21 20,30 .6; E tox 16,18 11,5; E tox 16,13 8,4.6; E tox 16,8 5,4; E red 16,3 2.6; l green 16,1 18,-3 .6; e lime 11,12 2,1.4; r white 9,17 10,18; r yellow 21,16 22,17; r white 14,8 15,8; r cyan 19,12 20,12', 32, 34, 1.4, 0.04 * s.wave(2), glow='tox', gain=0.12)
    bubbles(s.c, s.g, 32, 26, s.t, 6, 311, 15); s.foe(74, 34, h, r=8); s.trail(36, 14, 74, 34, (s.f - 6) / 5.0, 'tox', 8, 3, 12); s.hit(h, 74, 34, 'tox', 16, 16, 20, 1, 1); k = s.hold(h + 1, h + 3, 20, 23); little_skull(s.c, s.g, 74, 18 - 2 * k, 0.8 * k, 0.6, k) if k > 0.1 else None
    for i in range(4): a = (s.f - 12 - i) / 7.0; 0 <= a <= 1 and s.put('T tox 16,18 5; t white 15,18 2', 64 + i * 6, 38 + a * 16, 0.45 * (1 - a * 0.4), a=1 - a * 0.6, glow='tox')


@art('r_rotacion', 'gambling_den', 11, 'cyan', 'purple')
def _(s):
    n = 4; st = s.t * n; i0 = int(st); q = st - i0; e = q * q * (3 - 2 * q)
    for i in range(5):
        x = 29 + (i - e) * 15
        if i == 0: s.card(x - 8 * e, 34 + 30 * e, 'skill', 1.05 * (1 - 0.4 * e), -1.6 * e, 1 - e)
        else: s.card(x, 34 - 1.5 * math.sin((i + st) * 1.3), ('skill', 'attack', 'skill', 'attack')[i - 1], 1.05, 0.0, lit=0.25)
    s.card(74 + 26 * (1 - e), 34 - 10 * math.sin(e * math.pi), 'skill', 1.05, 0.7 * (1 - e), min(1.0, e * 3), lit=0.5 * (1 - e)); s.put('A cyan 16,16 14 25,155 1.2; P cyan 3,5 8,13 -1,14', 44, 32, 2.0, 0.0, a=0.8, glow='cyan', gain=0.5); s.put('A purple 16,16 14 205,335 1.2; P purple 29,27 24,19 33,18', 44, 32, 2.0, a=0.8, glow='purple', gain=0.5)
    for h in range(0, 24, 6): s.sparks(h, 74, 34, 'cyan', 7, (0.6, 1.8), 5, h)


@art('r_barrido_de_cartas', 'gambling_den', 11, 'red', 'gold')
def _(s):
    k = s.go(5, 11, ease_out) * (1 - s.go(18, 23)); s.put(GLOVE, 16 + 8 * k, 50 - 4 * k, 0.95, -0.7 + 1.1 * k)
    for i, y in enumerate((14, 32, 50)): s.foe(74 - 4 * (i % 2), y, 9 + i, r=6); s.hit(9 + i, 72 - 4 * (i % 2), y, 'red', 13, 11, 15, i, i == 1)
    for i in range(5): a0 = -1.15 + i * 0.5; r = 16 + 38 * k; s.card(18 + math.cos(a0 * (0.55 + 0.45 * k)) * r, 40 + math.sin(a0 * (0.55 + 0.45 * k)) * r * 0.75 - 4, ('attack', 'skill', 'attack', 'power', 'attack')[i], 0.8, a0 * 0.8 + math.pi / 2 * k + s.f * 0.35 * (0 < k < 0.98), lit=0.3 + 0.5 * k)
    for i in range(3): s.slash(7 + i, 40 + i * 8, 32, 1.25, 30 - i * 3, 2.4, 'gold', 4)


@art('r_doble_filo', 'fencing_hall', 11, 'steel', 'purple')
def _(s):
    hs = (8, 14); s.foe(66, 32, *hs, r=10); sp = s.go(4, 18); a = sp * 4 * math.pi; x = 30 + 24 * s.go(4, 8) * (1 - s.go(16, 22))
    s.put('P steel 14,8 14,-10 16,-14 18,-10 18,8; l white 15,-9 15,7 .5; P steel 14,24 14,42 16,46 18,42 18,24; l white 15,25 15,41 .5; P gold 9,8 23,8 22,11 10,11; P gold 9,24 23,24 22,21 10,21; L wine 16,12 16,20 1.5; e red 16,16 1.4', x, 33, 0.95, 0.6 + a, glow='steel', gain=0.12)
    if 5 <= s.f < 18: s.ring(x, 33, 24, 'purple', 0.6, 1.2); [s.slash(s.f, x + math.cos(a + q) * 22, 33 + math.sin(a + q) * 22, a + q + math.pi / 2, 14, 2.6, 'purple') for q in (0, math.pi)]
    for i, h in enumerate(hs): s.slash(h, 66, 32, (0.7, -0.7)[i], 24, 3.4, 'steel', 5); s.hit(h, 66, 32, 'steel', 18, 16, 20, i, 1 + i)


@art('r_bolsa_de_trucos', 'attic', 12, 'purple', 'gold')
def _(s):
    j = s.pop(4, 4); s.shadow(32, 58, 18); s.put(BAG, 32, 41 + j, 1.35 * (1 + 0.06 * j), 0.05 * math.sin(s.f * 2.2) * s.hold(1, 3, 5, 7)); s.hit(5, 32, 22, 'purple', 13, 14, 20)
    for i in range(3):
        a = s.go(5 + i * 2, 11 + i * 2, ease_out) * (1 - s.go(20, 23)); x, y = lerp(32, 52 + i * 13, a), lerp(26, 22 + i * 5, a) - math.sin(a * math.pi) * 13; a > 0.03 and s.put(DIRK, x, y + 1.2 * s.wave(1, i * 0.3), 0.85 * min(1.0, a * 2), 0.35 + (1 - a) * 6, a=1.0, glow='purple', gain=0.3); s.hit(11 + i * 2, 52 + i * 13, 22 + i * 5, 'purple', 9, 8, 11, i)
    for i in range(6): a = (s.f - 5) / 8.0; 0 <= a <= 1 and s.put('r %s 13,14 19,18' % ('yellow', 'pink', 'cyan')[i % 3], 32 + math.cos(i * 1.05) * a * 26, 24 - 18 * math.sin(a * 2.4) + i % 3 * 4 * a, 0.45, a * 8 + i)
    s.ward(32, 40, 19, 0.8 * s.hold(8, 10, 18, 22))


@art('r_golpe_de_suerte', 'wishing_plaza', 12, 'green', 'gold')
def _(s):
    h = 11; s.foe(72, 32, h, r=9); clover(s.c, s.g, 18, 18 + s.wave(1), 8 + 1.5 * s.pop(5, 5), 4, s.go(2, 5) if s.f < 21 else 1 - s.go(21, 24), 0.12 * s.wave(1), 0.6); s.hit(5, 18, 18, 'green', 14, 12, 20); k = s.go(7, h, lambda t: t * t) * (1 - s.go(16, 22))
    s.trail(18, 20, 30, 42, (s.f - 5) / 3.0, 'green', 5, 2); s.put(DIRK, lerp(28, 58, k), lerp(44, 36, k), 1.25, 1.15 + 0.2 * k, glow='green', gain=0.5 * s.hold(7, 8, 16, 20)); s.slash(h, 72, 32, -0.3, 26, 4.6, 'green', 6); s.hit(h, 72, 32, 'gold', 24, 24, 26, 1, 3)
    for i in range(5): a = (s.f - h) / 8.0; 0 <= a <= 1 and s.put(GOLDC, 72 + (i - 2) * 9 * a, 32 - 22 * math.sin(a * 2.6) + 10 * a, 0.28, w=abs(math.cos(a * 9 + i)) + 0.1, glow='gold')


@art('r_retirada_a_tiempo', 'balcony_scene', 12, 'cyan', 'purple')
def _(s):
    k = s.hold(7, 9, 16, 23); s.put('E navy 16,18 8; R iron 13,8 19,12; L straw 16,8 19,3 23,4 .8; e blue 12,14 2', lerp(8, 34, s.go(1, 5)), 46 - 18 * math.sin(math.pi * s.go(1, 5)) + 4, 0.9, s.f * 0.5, a=1 - s.go(5, 7)); s.hit(6, 34, 48, 'purple', 16, 16, 22, 1, 1)
    for i in range(9): r = (5 + (i * 3) % 5) * k; x = 34 + math.cos(i * 2.4) * 16 * k; y = 44 + math.sin(i * 2.4) * 9 * k - 5 * k; m = s.c.disc(x, y, r); s.c.put(m, PAL['purple'][0], 0.9); s.c.put(s.c.disc(x - 1.5, y - 1.5, r * 0.65), PAL['stone'][3], 0.7 * k)
    u = s.go(8, 15); 7 < s.f < 17 and cloak_ball(s.c, s.g, lerp(38, 92, u), 44 - 26 * math.sin(u * math.pi * 0.7), 6, s.f)
    s.put('E gold 16,16 10; e paper 16,16 7.6', 70, 20, 0.95 * s.hold(12, 15, 20, 23)); s.f >= 13 and s.put('L dark 16,16 16,11 .9', 70, 20, 0.95 * s.hold(12, 15, 20, 23), (s.f - 12) * 0.8); s.mana(70, 42, 2.8 * s.hold(15, 17, 20, 23)); s.hit(16, 70, 42, 'cyan', 12, 10, 15); s.ward(34, 42, 20, 0.7 * s.hold(8, 10, 15, 19))


@art('r_cobrar_el_favor', 'timber_alley', 11, 'gold', 'orange')
def _(s):
    h = 9; k = s.go(5, h, lambda t: t * t) * (1 - s.go(14, 21)); s.foe(70, 32, h, r=9); s.put(SIDE.replace('L purple 13,13 25,12 1.5; L purple 14,17 26,17 1.5; L purple 13,21 24,22 1.5', 'P purple 12,9 21,9 24,13 24,20 20,24 12,24; l pink 18,12 22,12 .4; l pink 18,16 23,16 .4; l pink 18,20 22,20 .4'), lerp(16, 46, k), 34, 1.45); s.hit(h, 62, 32, 'gold', 19, 18, 22, 1, 2)
    for i in range(7): a = (s.f - h - i * 0.5) / 9.0; 0 <= a <= 1 and s.put(GOLDC, 66 + (i - 3) * 8 * a, 30 - 26 * math.sin(a * 2.7) + 22 * a * a, 0.42, w=abs(math.cos(a * 10 + i)) + 0.1, glow='gold', gain=0.4)
    for i in range(5): s.put('E gold 16,16 9,4; e yellow 15,15 6,1.6', 52 + i * 8, 56 - (i % 2) * 3, 0.5 * s.hold(15 + i * 0.6, 16 + i * 0.6, 21, 23)); s.num('+6', 28, 12, 13, 21, 2)


@art('r_clones_de_sombra', 'mirror_hall', 12, 'purple', 'pink')
def _(s):
    k = s.hold(6, 11, 18, 23); s.hit(6, 44, 40, 'purple', 15, 16, 24, 1); s.smoke(6, 24, 46, 5, 8, 1.0, 6, 1, 'purple'); s.smoke(6, 64, 46, 5, 8, 1.0, 6, 2, 'purple')
    for sg in (-1, 1): k > 0.04 and (s.card(44 + sg * 24 * k, 33 + 2 * k, 'attack', 1.35, sg * 0.12 * k, 0.9 * k, false=1.0, lit=0.3), s.ring(44 + sg * 24 * k, 54, 9 * k, 'purple', 0.7 * k, 0.8, 0.3))
    s.card(44, 32 - 2 * k, 'attack', 1.5, lit=0.35 + 0.4 * s.pop(6, 5)); s.shadow(44, 56, 12)
    for i in range(3): s.num('0', 20 + i * 48, 11, 12, 20, 2, 'cyan') if i < 2 else None


@art('r_lluvia_de_monedas', 'gold_hall', 13, 'gold', 'yellow')
def _(s):
    for i, x in enumerate((16, 44, 72)): s.foe(x, 46, 6 + i * 2, 12 + i * 2, 18 + i, r=7)
    for i in range(20):
        a = ((s.f + i * 7.3) % 12) / 7.0
        if a <= 1: x = 6 + (i * 37) % 78; s.put(GOLDC, x, -8 + a * a * 54, 0.5, w=abs(math.cos(a * 7 + i)) + 0.12, glow='gold', gain=0.35); s.c.put(s.c.line(x, -14 + a * a * 54, x, -10 + a * a * 54 - 6), PAL['yellow'][2], 0.6)
    for i, x in enumerate((16, 44, 72)):
        for h in (6 + i * 2, 12 + i * 2, 18 + i): s.hit(h, x, 45, 'gold', 13, 12, 15, h, i == 1)
    for i in range(11): s.put('E gold 16,16 9,4; e yellow 15,15 6,1.6', 4 + i * 8, 60 - (i % 3) * 2, 0.55)


@art('r_cartas_voladoras', 'theatre', 12, 'red', 'gold')
def _(s):
    s.foe(74, 30, 6, 9, 12, 15, 18, r=9); s.put(GLOVE, 14 + 3 * abs(math.sin(s.f * 1.05)), 46, 1.05, 0.35 + 0.3 * math.sin(s.f * 1.05))
    for i in range(5):
        h = 6 + i * 3; u = (s.f - h + 5) / 5.0
        if 0 <= u <= 1: y = lerp(38, 30, u) + (-1) ** i * 12 * math.sin(u * math.pi); s.trail(20, 38, 72, 30, u, 'red', 5, 1.5, 0); s.card(lerp(20, 72, u), y, ('attack', 'skill', 'power', 'attack', 'skill')[i], 0.95, u * 9 + i, w=1, lit=0.5)
        s.hit(h, 72, 30, ('red', 'cyan', 'purple', 'gold', 'cyan')[i], 13, 10, 15, i, 1)
        a = (s.f - h) / 8.0; 0 < a <= 1 and s.card(72 - a * 12 + i * 2, 32 + a * a * 30, 'attack', 0.7, 2 + a * 4 + i, 1 - a)


@art('r_nido_de_viboras', 'swamp', 12, 'tox', 'green')
def _(s):
    s.shadow(30, 58, 22); s.put('P wood 1,20 31,20 27,31 5,31; l straw 2,22 30,25 .6; l straw 3,26 29,22 .6; l choc 6,30 26,27 .6; l straw 5,20 9,30 .5; l choc 22,20 20,30 .5; E dark 16,20 14,3.4; E bone 11,19 3,2.4; E bone 17,18.6 3,2.4; E tox 22,19.4 2.6,2.2', 30, 44, 1.4)
    for i, (x, h) in enumerate(((18, 3), (31, 7), (43, 11))):
        k = s.go(h, h + 4, ease_out) * (1 - s.go(20, 23)); w = math.sin(s.t * 4 * math.pi + i) * 2
        if k > 0.03:
            pts = [(x + math.sin(j * 0.9 + s.t * 12 + i) * 3 * (j / 6.0), 49 - j * 4.4 * k * (1 + 0.15 * i)) for j in range(7)]
            for j, (px, py) in enumerate(pts): s.put('E green 16,16 9; e lime 14,13 3', px, py, 0.34)
            s.put(SNAKE_HEAD + ('; l red 29,16 34,18 .5; l red 34,18 36,16 .4; l red 34,18 36,20 .4' if s.f % 6 < 3 else ''), pts[-1][0] + 4 + w, pts[-1][1] - 3, 0.62, 0.1 * w)
    for i, y in enumerate((18, 36, 52)): s.foe(76 - 7 * (i % 2), y, 14 + i, r=6); s.trail(44, 22, 76 - 7 * (i % 2), y, (s.f - 11 - i) / 3.0, 'tox', 6, 2, 7); s.hit(14 + i, 76 - 7 * (i % 2), y, 'tox', 12, 10, 14, i)


@art('r_ojo_clinico', 'clock_tower', 13, 'green', 'gold')
def _(s):
    k = s.hold(2, 9, 18, 23); h = 12; s.foe(50, 31, h, r=11); x, y = lerp(26, 50, k) + 3 * s.wave(1) * (1 - k), lerp(20, 31, k); s.put('O gold 16,16 13 1.8; o yellow 16,16 11.4 .5; L gold 25,26 33,36 1.5', x, y, 1.5); m = s.c.disc(x, y, 17); s.c.put(m & (s.c.B < 0.16), PAL['glass'][2]); s.put('A white 16,16 9.6 110,160 .9', x, y, 1.5)
    for i in range(4): a = i * math.pi / 2; q = 17 - 8 * k; s.ray(x + math.cos(a) * q, y + math.sin(a) * q, x + math.cos(a) * (q - 6), y + math.sin(a) * (q - 6), 0.6, 'green', k)
    s.hit(h, 50, 31, 'green', 23, 22, 26, 1, 1); s.put('S yellow 16,17 8', 50, 31, 1.0 * s.hold(h, h + 2, 18, 21), glow='yellow', gain=0.7); s.card(78, 34 - 6 * s.go(14, 17), 'attack', 0.95 * s.hold(13, 16, 20, 23), 0.15); clover(s.c, s.g, 10, 50, 6, 4, 1, 0.1 * s.wave(1), 0.5)


@art('r_hilo_de_marioneta', 'theatre', 12, 'purple', 'red')
def _(s):
    t = 0.14 * s.wave(1); lift = 4 * s.hold(5, 9, 14, 20); cx, cy = 44, 42 - lift; hx, hy = 44 + 2 * s.wave(1), 9 - lift * 0.4
    s.put('L wood 2,16 30,16 1.4; L wood 16,9 16,23 1.4; e gold 16,16 1.8', hx, hy, 1.15, t)
    for dx, dy in ((-7, -9), (7, -9), (-7, 8), (7, 8)): s.c.put(s.c.line(hx + dx * 2.0, hy + (dx * 2 * t), cx + dx, cy + dy), PAL['pink'][2], 0.9); s.g.add(s.c.line(hx + dx * 2.0, hy + dx * 2 * t, cx + dx, cy + dy), light('pink'), 0.35)
    s.card(cx, cy, 'attack', 1.35, 0.1 * s.wave(2) * s.hold(4, 8, 15, 20), false=1.0, lit=0.3); s.put('L red -4,10 4,14 1; L red 28,14 36,10 1; L choc 12,28 10,35 1; L choc 20,28 22,35 1', cx, cy, 0.95, 0.15 * s.wave(3)); s.hit(9, cx, cy, 'purple', 15, 14, 22); s.ward(cx, cy, 23, s.hold(9, 11, 18, 22)); s.put(GLOVE, 72, 12, 0.8, 2.6)


@art('r_tirar_hasta_ganar', 'gambling_den', 14, 'gold', 'yellow')
def _(s):
    hs = (5, 10, 15)
    for i, h in enumerate(hs):
        u = (s.f - h + 5) / 5.0
        if 0 <= u < 1: y = 46 - 34 * math.sin(u * math.pi); face_coin(s.c, s.g, 30, y, u * 6 * math.pi, 8, True, 0.5); s.trail(30, 46, 30, 12, 1 - abs(2 * u - 1), 'gold', 3, 1.2)
        s.hit(h, 30, 46, 'gold', 14, 12, 20, i, i == 2); s.put('S yellow 16,17 11', 56 + i * 12, 52, 0.5 * s.hold(h, h + 2, 21, 23), glow='yellow', gain=0.6)
    if s.f >= 15: face_coin(s.c, s.g, 30, 46, 0.0, 8, True, 0.4 + 0.6 * s.pop(15, 6))
    s.put('E dark 16,16 14,3', 30, 56, 0.9); n = sum(s.f >= h for h in hs); n and s.f < 22 and s.multi(2 * n, 66, 24, max(h for h in hs if s.f >= h), 2 if n < 3 else 3)


@art('r_sombra_larga', 'lantern_alley', 13, 'purple', 'red')
def _(s):
    k = 0.35 + 0.65 * s.hold(2, 14, 19, 23); s.put('P gold 11,2 21,2 23,22 9,22; p yellow 12,6 20,6 21,18 11,18; L iron 16,-2 16,2 1; R iron 8,22 24,25', 9, 48, 0.85, glow='yellow', gain=0.5); s.glow(9, 47, 26, 'yellow', 0.6)
    s.put(DIRK, 28, 48, 0.9, 0.05); L = 58 * k; m = s.c.poly([(31, 57), (34, 60), (34 + L * 0.72, 40 - 22 * k), (36 + L, 28 - 24 * k), (30 + L * 0.62, 34 - 16 * k)]); s.c.put(m, PAL['purple'][0]); s.c.put(m & (s.c.B < 0.5), PAL['dark'][0]); from_edge = m & ~s.c.poly([(33, 58), (35, 60), (35 + L * 0.7, 41 - 22 * k), (34 + L, 30 - 24 * k), (32 + L * 0.62, 36 - 16 * k)]); s.c.put(from_edge, PAL['purple'][2]); s.g.add(from_edge, light('purple'), 0.8)
    x, y = 36 + L * 0.7, 38 - 24 * k; s.put('L purple 4,10 28,22 1.6', x - 6, y + 6, 0.8, 0.5); s.foe(78, 16, 14, r=7); s.hit(14, 78, 16, 'purple', 17, 16, 20, 1, 2)
    for i, h in enumerate((4, 8, 12)): s.up(h, 48 + i * 8, 54, 'purple', 2, 6)


@art('r_invertir_en_una_misma', 'vault', 14, 'gold', 'green')
def _(s):
    n = s.hold(2, 15, 20, 23)
    for i in range(5):
        hgt = (6 + i * 7.5) * max(0.0, min(1.0, n * 5 - i)); x = 12 + i * 11
        for j in range(int(hgt / 3.2)): s.put('E gold 16,16 11,4.4; e yellow 15,14.6 8,2', x, 55 - j * 3.2, 0.5)
    pts = [(8, 48), (22, 40), (32, 42), (46, 26), (58, 14)]; q = n * 4
    for i in range(4):
        u = max(0.0, min(1.0, q - i)); u > 0 and s.ray(*pts[i], lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u), 1.3, 'green', 0.95)
    k = s.hold(14, 16, 20, 23); s.put('P green 16,2 27,16 5,16', 60, 12, 0.6 * k, 0.65, glow='green', gain=0.7); s.put(DIRK, 74, 38, 0.9 + 0.5 * n, 0.12, glow='gold', gain=0.15 + 0.5 * n); s.hit(15, 74, 32, 'gold', 17, 16, 24, 1, 1); s.up(15, 74, 54, 'gold', 3, 7)


@art('r_manos_de_seda', 'ballroom', 13, 'cyan', 'pink')
def _(s):
    w = s.wave(1) * 1.5
    for sx in (-1, 1): s.put(GLOVE.replace('purple', 'white').replace('pink', 'grey'), 44 + sx * (27 - 5 * s.hold(9, 12, 18, 22)), 42 + sx * w, 1.05, sx * 0.55, w=-sx)
    for i in range(3): h = 2 + i * 3; u = s.go(h, h + 4); s.card(lerp(22, 44, u) + (i - 1) * 9 * (1 - s.go(10, 13)), 50 - 24 * u, 'skill', 0.72 * (1 - s.go(10, 13)) * min(1.0, u * 3), (i - 1) * 0.3); s.f < 11 and u > 0.9 and s.num('0', 44 + (i - 1) * 9, 12, h + 3, 11, 1, 'cyan')
    for i in range(3): s.put('L pink 2,16 10,12 18,20 30,14 .9', 44, 30 + (i - 1) * 7, 1.1, 0.2 * s.wave(1, i * 0.3), a=0.7, glow='pink', gain=0.4)
    s.gather(8, 5, 44, 26, 'cyan', 16, 22); s.mana(44, 26 - 2 * s.go(13, 16), 4.2 * s.hold(12, 14, 20, 23)); s.hit(13, 44, 26, 'cyan', 19, 18, 26, 1)


@art('r_polvora_en_la_manga', 'back_street', 11, 'fire', 'orange')
def _(s):
    s.put('P purple -4,8 18,10 20,24 -4,28; l pink -2,11 16,13 .5; P gold 16,9 21,10 23,24 18,25; L skin 20,16 28,14 2; L skin 20,20 28,20 1.8', 20, 38, 1.3)
    for i in range(2): h = 2 + i * 3; a = (s.f - h) / 6.0; 0 <= a <= 1 and (s.card(46 + a * 12, 40 + a * a * 18 - i * 4, 'attack' if i else 'skill', 0.85, a * 3, 1 - a * 0.7), None)
    x = lerp(34, 60, s.go(6, 11, lambda t: t)); 6 <= s.f < 12 and (s.star(x, 40 - 8 * math.sin((x - 34) / 26.0 * math.pi), 6, 'yellow'), s.sparks(s.f - 1, x, 40 - 8 * math.sin((x - 34) / 26.0 * math.pi), 'fire', 8, (0.6, 2.0), 4, s.f)); pts = [(34 + j * 2.6, 40 - 8 * math.sin(j / 10.0 * math.pi)) for j in range(11)]
    [s.c.put(s.c.line(*p, *q), PAL['grey'][2]) for p, q in zip(pts, pts[1:]) if p[0] >= x or s.f < 6 and s.f > 0]; s.hit(12, 62, 36, 'fire', 22, 24, 26, 1, 2); s.smoke(12, 62, 32, 6, 8, 1.1, 7, 2); u = s.go(13, 17, ease_out); s.card(lerp(62, 70, u), lerp(36, 26, u), 'attack', 1.3 * s.hold(12, 15, 20, 23), 0.12, lit=0.7)


@art('r_cultivo', 'swamp_night', 14, 'tox', 'lime')
def _(s):
    s.put('P glass 2,10 16,-2 30,10 30,32 2,32', 44, 34, 1.75, a=0.16); s.put('L grey 2,10 16,-2 30,10 .7; L grey 2,10 2,32 .7; L grey 30,10 30,32 .7; l grey 2,20 30,20 .4; l grey 16,-2 16,32 .4', 44, 34, 1.75); s.put('P choc 1,27 31,27 30,33 2,33; l wood 2,28 30,28 .6', 44, 34, 1.65)
    for i, x in enumerate((26, 44, 62)):
        k = [0.45, 0.45, 0.45][i] + 0.75 * s.go(5 + i * 3, 10 + i * 3, ease_out) * (1 - s.go(20, 23)); s.put(f'L green 16,32 14,22 16,12 1.1; P green 15,24 6,21 9,27; P green 15,20 25,17 22,23; E tox 16,9 {4 + 3 * k:.1f}; e lime 14,7 {1.6 + k:.1f}; e ink 14.6,9 .9; e ink 18,9 .9; e ink 16.2,11.6 1,.6', x, 51 - 13 * k, 0.4 + 0.72 * k, 0.08 * s.wave(1, i * 0.3), glow='tox', gain=0.12 + 0.3 * k); s.hit(8 + i * 3, x, 34, 'tox', 14, 12, 18, i)
    bubbles(s.c, s.g, 44, 26, s.t, 8, 733, 24); s.num('x3', 76, 9, 15, 21, 2, 'tox')


@art('r_mas_rapida_que_la_vista', 'gambling_den', 12, 'gold', 'pink')
def _(s):
    for i in range(6): a = s.t * 4 * math.pi + i * 1.047; x, y = 44 + math.cos(a) * 25, 33 + math.sin(a) * 15; q = 0.3 + 0.7 * ((i + 1) / 6.0); s.put(GLOVE, x, y, 0.62, a + math.pi / 2, a=q * 0.75, only=None if i == 5 else 'purple', glow='pink', gain=0.12)
    for i in range(8): a = s.t * 6 * math.pi + i * math.pi / 4; s.card(44 + math.cos(a) * 14, 33 + math.sin(a) * 9, ('attack', 'skill', 'power', 'skill')[i % 4], 0.6, a, 0.9, lit=0.3)
    for i in range(12): a = i * math.pi / 6 + 0.2; r = 28 + (s.f * 3 + i * 5) % 14; s.ray(44 + math.cos(a) * r, 32 + math.sin(a) * r * 0.75, 44 + math.cos(a) * (r + 9), 32 + math.sin(a) * (r + 9) * 0.75, 0.6, 'gold', 0.7)
    s.put('E gold 16,16 6; e yellow 15,15 3', 44, 33, 0.6 + 0.2 * s.wave(3), glow='yellow', gain=0.9); [s.hit(h, 44, 33, 'gold', 13, 10, 22, h) for h in (0, 8, 16)]


@art('r_fabrica_de_copias', 'cellar', 12, 'purple', 'gold')
def _(s):
    s.put('R iron -6,24 38,28; r steel -6,24 38,25; e grey 0,26 2; e grey 8,26 2; e grey 16,26 2; e grey 24,26 2; e grey 32,26 2', 44, 42, 1.6); p = s.go(3, 6, lambda t: t * t) * (1 - s.go(8, 11)) + s.go(15, 18, lambda t: t * t) * (1 - s.go(20, 23)); s.put('R steel 13,-14 19,6; P purple 5,6 27,6 29,14 3,14; r gold 5,6 27,7; r pink 6,11 26,12', 44, 28 + 15 * p, 1.05)
    s.put('P iron 4,-4 28,-4 28,4 4,4; e red 8,0 1.6; e tox 14,0 1.6; r yellow 19,-2 25,2', 44, 12, 1.1)
    for i in range(4): x = -8 + ((s.f / 12.0 + i) % 4) * 26; done = x > 45; s.card(x, 47, 'attack', 0.95, 0.0, 1.0, false=1.0 if done else 0.0, lit=0.25)
    for h in (6, 18): s.hit(h, 44, 46, 'purple', 15, 16, 20, h, 1); s.smoke(h, 24, 44, 4, 7, 0.8, 5, h); s.smoke(h, 64, 44, 4, 7, 0.8, 5, h + 1)
    s.num('0', 80, 12, 0, 24, 2, 'cyan')


@art('r_robo_del_siglo', 'vault', 13, 'gold', 'purple')
def _(s):
    o = s.hold(4, 9, 19, 23); s.put('E stone 16,16 18; E black 16,16 14.5', 50, 32, 1.55); s.glow(50, 32, 30, 'gold', 0.8 * o)
    for i in range(7): s.put(GOLDC, 40 + i * 4 - (i % 2) * 2, 48 - (i % 3) * 3, 0.42, a=o)
    y = 34 - 3 * s.wave(1); up = s.go(12, 18) * (1 - s.go(20, 24)); s.c.put(s.c.line(50, 0, 50, 24 - 16 * up), PAL['paper'][2], s.hold(9, 11, 19, 22)); relic(s.c, s.g, 50, y - 20 * up, 2, 1.9, lit=0.6) if s.f >= 5 and s.f < 23 else None
    s.put('E steel 16,16 14; E iron 16,16 10.4; O steel 16,16 6 1.2; l steel 16,5 16,27 1; l steel 5,16 27,16 1; l steel 8,8 24,24 .8; l steel 8,24 24,8 .8; e gold 16,16 2.4; e white 9,6 1.2', 50 - 29 * o, 32, 1.55, -o * 2.2, w=1 - 0.55 * o); s.hit(9, 50, 32, 'gold', 16, 14, 24, 1); s.put(SIDE, lerp(-14, 16, s.hold(0, 4, 5, 9)), 32, 0.95); s.put('P purple 10,2 22,2 20,14 12,14; E dark 16,16 6,5; e yellow 13.6,16 .9; e yellow 18.4,16 .9', 78, 52, 0.9)
