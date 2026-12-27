"""Animated pixel-art illustrations for the third lot of cards, second part: the Warrior's (Domain LegendContent; 88x64, 24 frames at 12 fps, seamless loop). The words of the drawings are in legend_kit.py."""
import math

from legend_kit import Gallery, room, lerp, ease_out, PAL
from rogue_art import K
from warrior_pool_art import sword, shield, arrow_w, blood_drop, splash, life_heart
from warrior_pool_art_2 import war_horn, sound_rings, gauntlet, helm, greataxe
from warrior_pool_art_3 import cuirass
from strategy_art_4 import soldado, charge
from strategy_art_3 import wound
from legend_art import HELM, CROWN

art = Gallery(); CARDS, render = art.CARDS, art.render

SHIELD = 'P red 5,3 27,3 27,17 16,31 5,17; p wine 16,3 27,3 27,17 16,31; l gold 5,3 27,3 27,17 16,31 5,17 5,3 .7; P gold 16,8 20,13 16,20 12,13'
IRON = 'P steel 5,3 27,3 27,17 16,31 5,17; p iron 16,3 27,3 27,17 16,31; l white 7,5 7,15 .6; E iron 16,13 3.4; e steel 15,12 1.2'
BLADE = 'P steel 14,-10 16,-14 18,-10 18.6,17 13.4,17; l white 15,-9 15,15 .5; P gold 8,17 24,17 23,20 9,20; L wine 16,21 16,28 1.4; E gold 16,30 1.8'
AXE = 'L wood 16,-4 16,34 1.4; P steel 15,-2 5,-7 0,3 3,12 15,8; P steel 17,-2 27,-7 32,3 29,12 17,8; l white 2,-1 1,5 .6; l white 30,-1 31,5 .6; r gold 14,-3 17,9'
BOOT = 'P choc 8,-6 20,-6 20,18 30,22 31,30 8,30; r iron 7,29 31,32; r gold 8,-2 20,0; r gold 8,8 20,10; l white 10,-4 10,26 .6; P steel 20,18 30,22 31,28 22,28'
HORSE = 'P iron 6,30 6,18 12,8 14,1 17,6 22,6 31,16 32,21 27,24 20,20 17,24 18,31; l steel 14,8 20,8 29,17 .8; e red 20,12 1.6; P red 6,24 2,16 6,8 12,3 11,10; p black 29,19 31,20 29,21; l gold 12,14 20,19 .8'
PAW = 'E choc 16,18 12,10; e brown 16,18 1; P bone 5,10 3,0 9,8; P bone 12,7 12,-4 16,7; P bone 19,7 22,-4 23,8; P bone 26,11 31,1 29,13; e wine 16,20 5,4; e wine 9,14 2; e wine 14,12 2; e wine 19,12 2; e wine 24,15 2'.replace('brown', 'choc')


@art('wr_morderse_el_labio', 'infirmary', 11, 'red', 'cyan')
def _(s):
    y = 30 + 0.8 * s.pop(7, 4); b = s.hold(3, 7, 14, 20)
    s.put(f'P wine 1,14 9,8 16,11 23,8 31,14 27,24 16,{27 + b:.1f} 5,24; p red 1,14 9,9 16,12 23,9 31,14 16,17; p red 4,19 16,{21 + b:.1f} 28,19 25,24 16,26 7,24; p black 5,16 27,16 24,20 8,20; r white 9,15 13,{17 + b * 3:.1f}; r white 14,15 18,{17 + b * 3:.1f}; r white 19,15 23,{17 + b * 3:.1f}; l pink 7,12 11,11 .5', 44, y, 1.6)
    a = s.f - 8
    if 0 <= a < 6: blood_drop(s.c, s.g, 47, 40 + a * a * 0.6, 1.0 + 0.1 * a)
    splash(s.c, s.g, s.f, 13, 47, 57, 5); s.hit(7, 46, 37, 'red', 12, 8, 14); s.ward(16, 38, 9, s.hold(10, 12, 20, 23)); s.card(73, 40 - 5 * s.go(11, 14), 'attack', 0.9 * s.hold(10, 13, 20, 23), 0.15)


@art('wr_toque_de_corneta', 'war_camp', 12, 'gold', 'orange')
def _(s):
    k = s.pop(5, 5); war_horn(s.c, s.g, (4, 40 - 2 * k), (16, 40), (27, 24 - 2 * k), flare=0.6 * k)
    for h in (4, 7): sound_rings(s.c, s.g, 29, 22, s.f - h, 7, -0.35)
    for i, x in enumerate((54, 73)): r = s.go(8 + i * 3, 12 + i * 3) * (1 - s.go(21, 23)); r > 0.05 and soldado(s.c, s.g, x, 40, s.t, 1.25, a=min(1.0, r * 1.2), rise=r, lit=0.4 * s.pop(12 + i * 3, 4)); s.hit(10 + i * 3, x, 50, 'gold', 11, 10, 14, i)


@art('wr_respirar_hondo', 'mountain_top', 13, 'gold', 'cyan')
def _(s):
    k = s.hold(1, 10, 17, 23); cuirass(s.c, s.g, 32, 34 - 1.5 * k, glow=0.5 * k, t=s.t)
    for i in range(3):
        for j, y in enumerate((14, 24, 34)): a = ((s.f / 12.0) + i / 3.0 + j * 0.13) % 1; s.f < 12 and s.put('L white 6,16 26,16 1', lerp(92, 40, a), y + math.sin(a * 6 + j) * 2 + (32 - y) * a * 0.6, 0.35, a=(1 - a) * 0.9, glow='cyan')
    r = 3 + 7.5 * k; charge(s.c, s.g, 68, 32, r, s.t, 1.0 + 0.6 * s.pop(12, 4), min(1.0, k * 1.4)) if k > 0.08 else None; s.gather(3, 9, 68, 32, 'gold', 18, 24); s.hit(12, 68, 32, 'gold', 15, 12, 20); s.ward(32, 34, 17, 0.8 * s.hold(12, 14, 19, 23))


@art('wr_empellon', 'gate_courtyard', 11, 'steel', 'red')
def _(s):
    h = 10; k = s.go(6, h, lambda t: t * t) * (1 - s.go(16, 22)); back = s.hold(2, 5, 6, 8); s.foe(72 + 5 * s.hold(h, h + 2, h + 4, 20), 32, h, r=9); x = 22 + 27 * k - 7 * back
    for i in range(4): s.put('L steel 4,16 26,16 .8', x - 16 - i * 3, 20 + i * 8, 0.55, a=0.8 * s.hold(6, 8, h, h + 3))
    s.put(SHIELD, x, 33, 1.35, 0.12 * back, w=0.72 + 0.1 * k); s.hit(h, 62, 32, 'steel', 20, 20, 24, 1, 3); s.up(12, 72, 20, 'red', 2, 7); s.smoke(h, 20, 54, 4, 7, 0.9, 6, 2)


@art('wr_cabezazo', 'arena_night', 11, 'fire', 'red')
def _(s):
    h = 10; k = s.go(7, h, lambda t: t * t) * (1 - s.go(14, 22)); b = s.hold(2, 6, 7, 9); s.foe(70, 32, h, r=9); s.put(HELM, 24 + 28 * k - 9 * b, 32 - 3 * b + 2 * k, 1.45, 0.55 * k - 0.35 * b); s.hit(h, 62, 30, 'fire', 21, 20, 22, 3, 3)
    for i in range(4): a = s.t * 4 * math.pi + i * math.pi / 2; s.star(70 + math.cos(a) * 13, 17 + math.sin(a) * 4, 3.5 * s.hold(h + 2, h + 4, 20, 23), 'yellow')
    a = s.f - h
    if 0 <= a < 7: blood_drop(s.c, s.g, 42 + a, 30 + a * a * 0.6, 0.9)


@art('wr_golpe_de_rebote', 'armory', 9, 'steel', 'cyan')
def _(s):
    hs = (8, 16); s.foe(74, 26, hs[0], r=8); u = (s.f - 3) / 5.0 if s.f < 8 else 1 - (s.f - 8) / 8.0 if s.f < 16 else 0; u = max(0.0, min(1.0, u)); arc = 14 * math.sin(u * math.pi) * (1 if s.f < 8 else -1); x, y = lerp(20, 68, u), lerp(36, 27, u) - arc
    s.trail(20, 36, 68, 27, u, 'steel', 6, 2.4, 14) if s.f < 8 else None
    s.put('E red 16,16 12; E gold 16,16 9.4; E red 16,16 8; E steel 16,16 3.6; e white 15,15 1.4; l gold 16,5 16,8 .8; l gold 16,24 16,27 .8; l gold 5,16 8,16 .8; l gold 24,16 27,16 .8', x, y, 0.95, s.f * 1.1, w=0.7 + 0.3 * math.cos(s.f)); s.hit(8, 70, 27, 'steel', 18, 18, 20, 1, 2); s.ward(20, 36, 16, s.hold(16, 17, 20, 23)); s.hit(16, 20, 36, 'cyan', 12, 10, 16, 2)


@art('wr_embestida_a_caballo', 'dusk_field', 12, 'gold', 'red')
def _(s):
    h = 11; k = s.go(5, h, lambda t: t * t) * (1 - s.go(17, 23)); hop = abs(math.sin(s.t * 6 * math.pi)) * 2.5; s.foe(76, 30, h, r=8); x = 20 + 30 * k; s.shadow(x, 55, 16)
    for i in range(5): s.put('L gold 2,16 28,16 1', x - 22 - i * 5, 20 + i * 7, 0.6, a=0.9 * s.hold(6, 9, h + 1, h + 4), glow='gold')
    s.put('L wood -6,16 30,16 1; P steel 30,13 42,16 30,19; P gold 26,10 29,16 26,22 23,16', x + 13, 40 - hop, 0.9, -0.24 + 0.12 * k); s.put(HORSE, x, 34 - hop, 1.45, 0.1 * k, glow='gold', gain=0.18 * k); s.smoke(6, x - 16, 54, 5, 8, 0.9, 6, 1); s.smoke(10, x - 8, 54, 5, 8, 0.9, 6, 2); s.hit(h, 74, 31, 'gold', 21, 20, 24, 2, 3)
    charge(s.c, s.g, 9, 12, 4.5 + 0.5 * s.wave(2), s.t)


@art('wr_formacion_tortuga', 'siege_night', 12, 'gold', 'cyan')
def _(s):
    k = s.hold(1, 6, 20, 23); s.shadow(44, 57, 34)
    for i, h in enumerate((9, 12, 15)):
        x = 26 + i * 19; u = (s.f - h + 4) / 4.0
        if 0 <= u <= 1: arrow_w(s.c, s.g, lerp(x - 24, x, u), lerp(-14, 19, u), 0.95)
        s.hit(h, x, 19, 'steel', 11, 10, 14, i, i == 1)
    for i in range(4): s.put(SHIELD.replace('P gold 16,8 20,13 16,20 12,13', 'E gold 16,14 3'), 15 + i * 19.5, 45 + 16 * (1 - k), 0.98)
    for i in range(3): s.put('P red 2,10 30,10 26,20 6,20; l gold 2,10 30,10 26,20 6,20 2,10 .6; E gold 16,15 3.6,2', 25 + i * 19.5, 25 - 14 * (1 - k), 0.98, 0.0, a=k)
    s.ward(44, 38, 26, 0.7 * s.hold(9, 11, 18, 22))


@art('wr_lanzar_el_arma', 'weapon_field', 12, 'steel', 'red')
def _(s):
    s.foe(72, 28, 11, 17, r=9)
    for i, (h, t, sc) in enumerate(((11, AXE, 0.85), (17, BLADE, 0.8))):
        u = (s.f - h + 5) / 5.0; x0, y0 = 14 + i * 10, 40 + i * 4
        if u < 0 or s.f >= 21: s.put(t, x0, y0, sc, 0.12 - 0.3 * i, a=1 if u < 0 else s.go(20, 23))
        elif u <= 1: x, y = lerp(x0, 68, u), lerp(y0, 28, u) - math.sin(u * math.pi) * 15; s.put(t, x, y, sc, u * 11); s.ring(x, y, 12, 'steel', 0.5, 0.8)
        else: s.put(t, 66 + i * 6, 29 + i * 2, sc, 2.0 + i * 0.9)
        s.hit(h, 70, 28, 'steel' if i else 'fire', 18, 16, 20, i, 2)


@art('wr_abrir_la_cicatriz', 'blood_altar', 12, 'red', 'orange')
def _(s):
    k = s.hold(4, 10, 18, 23); gauntlet(s.c, s.g, 34, 38, fury=0.8 * k, flash=0.5 * s.pop(10, 3), s=1.7); w = 1 + 4 * k; s.put(f'P wine 6,15 12,{14 - w:.1f} 22,{14 - w * 0.7:.1f} 28,16 20,{18 + w:.1f} 10,{17 + w * 0.7:.1f}; p fire 9,15.4 16,{15 - w * 0.5:.1f} 25,16 16,{16.6 + w * 0.5:.1f}; l bone 11,{12 - w:.1f} 11,{19 + w:.1f} .5; l bone 16,{11 - w:.1f} 16,{20 + w:.1f} .5; l bone 21,{12 - w:.1f} 21,{20 + w:.1f} .5', 26, 38, 0.95, -0.12, glow='red', gain=0.2 + 0.6 * k)
    s.hit(10, 28, 38, 'red', 16, 18, 22, 1, 1); s.up(10, 28, 22, 'red', 3, 9); u = s.go(12, 16); wound(s.c, s.g, 72, 30 + 14 * u, 1.35, 0.15, lit=0.5, a=s.hold(12, 14, 20, 23)) if s.f >= 12 else None
    for i in range(2): a = s.f - 11 - i * 3; 0 <= a < 5 and blood_drop(s.c, s.g, 24 + i * 7, 46 + a * a * 0.5, 0.9)


@art('wr_segundo_plato', 'tavern', 12, 'red', 'green')
def _(s):
    s.shadow(36, 57, 24); s.put('E white 16,24 15,4; E grey 16,23.4 11,2.4; E orange 14,16 9.4,7; e choc 12,20 6,2; e yellow 10,12 2.6,1.6; L bone 22,12 29,5 1.2; E bone 30,4 1.6; E bone 28,3 1.6; P green 3,22 8,18 10,23; E red 25,21 2', 34, 38, 1.5)
    for i in range(3): a = (s.t + i / 3.0) % 1; s.put('L white 16,24 14,16 18,8 .8', 24 + i * 9, 24 - a * 16, 0.5, a=(1 - a) * 0.7)
    g = 1.0 + 0.45 * s.hold(9, 13, 20, 23); life_heart(s.c, s.g, 70, 26, g + 0.15 * s.pop(9, 4), 1.0, green=0.3 * s.pop(9, 8)); s.gather(4, 6, 70, 26, 'orange', 14, 26); s.hit(9, 70, 26, 'green', 14, 10, 20)
    for i in range(3): a = (s.f - 11 - i * 2) / 7.0; 0 <= a <= 1 and s.put('R green 14,8 17,23; R green 8,14 23,17', 60 + i * 10, 46 - a * 20, 0.34, a=1 - a * 0.7, glow='green')


@art('wr_anda_la_osa', 'dark_wood', 11, 'orange', 'red')
def _(s):
    h = 9; k = s.go(6, h + 1) * (1 - s.go(15, 22)); b = s.hold(2, 5, 6, 8)
    for i, (x, y) in enumerate(((70, 18), (76, 34), (68, 50))): s.foe(x, y, h + i, r=6); s.put('P purple 9,8 23,8 16,22', x, y - 10, 0.34 * s.hold(h + 3, h + 5, 20, 23), glow='purple')
    s.put('L choc -6,40 14,24 7', 22 + 18 * k, 34 - 10 * b + 6 * k, 1.35, -0.6 * b + 0.75 * k); s.put(PAW, 22 + 20 * k, 32 - 12 * b + 6 * k, 1.35, 0.5 - 0.6 * b + 0.95 * k)
    for i in range(4): s.slash(h + (i > 1), 66 + i * 3, 22 + i * 8, 0.72, 18, 2.6, 'orange', 5)
    s.hit(h, 68, 30, 'orange', 20, 20, 22, 1, 3)


@art('wr_piedra_sobre_piedra', 'quarry', 15, 'steel', 'gold')
def _(s):
    s.shadow(44, 58, 30); lands = (4, 9, 14, 14); spots = ((44, 48), (44, 34), (30, 20), (58, 20)); widths = (1.9, 1.5, 0.95, 0.95); out = s.go(20, 23)
    for i, h in enumerate(lands):
        u = 1.0 if s.f >= h else max(0.0, (s.f - h + 4) / 4.0)
        if u <= 0 or out >= 1: continue
        x, y = spots[i]; y -= (1 - u * u) * 60; s.put(f'P stone 0,8 32,8 32,24 0,24; l grey 1,9 31,9 .6; l black 10,9 12,15 9,23 .4; l black 22,24 20,18 24,12 .4; S gold 16,16 {4.5 if i else 5} 4', x, y, widths[i] * 0.85, a=1 - out); s.smoke(h, x, y + 8, 5, 6, 0.8, 9, i); s.hit(h, x, y + 6, 'steel', 9 + i * 2, 8, 14, i, 1 if i < 3 else 0)
    s.ward(44, 36, 27, 0.8 * s.hold(14, 16, 19, 22)); s.num('x2', 76, 10, 9, 13, 2); s.num('x4', 76, 10, 14, 21, 2)


@art('wr_voluntarios', 'war_camp', 14, 'gold', 'red')
def _(s):
    s.put('L wood 6,-10 6,34 1.2; P red 7,-9 27,-6 22,0 28,6 7,8; S gold 15,-1 4', 12, 34, 1.15 + 0.03 * s.wave(2)); u = s.hold(2, 5, 7, 9); s.card(lerp(44, 44, u), 12 + 2 * s.wave(1), 'skill', 0.95, lit=0.3 + 0.6 * s.pop(5, 5)); s.hit(5, 44, 12, 'gold', 11, 10, 16)
    for i in range(3): h = 7 + i * 3; r = s.go(h, h + 4) * (1 - s.go(21, 23)); s.trail(44, 16, 36 + i * 19, 50, (s.f - h + 2) / 4.0, 'gold', 5, 1.8, 4); r > 0.05 and soldado(s.c, s.g, 36 + i * 19, 42, s.t + i * 0.2, 1.1, a=min(1.0, r * 1.2), rise=r, lit=0.4 * s.pop(h + 3, 4)); s.hit(h + 2, 36 + i * 19, 52, 'gold', 9, 8, 12, i)


@art('wr_colera_creciente', 'burning_ruins', 15, 'fire', 'red')
def _(s):
    hs = (4, 10, 16); n = sum(s.f >= h for h in hs) if s.f < 21 else 0; k = n / 3.0; j = s.pop(4, 3) + s.pop(10, 3) + s.pop(16, 3)
    from mage_art import flame
    for i in range(3 + 2 * n): flame(s.c, s.g, 24 + (i - (2 + 2 * n) / 2.0) * 6, 56, 14 + 9 * n + (i % 2) * 5, 6 + n, s.t, i * 0.37)
    gauntlet(s.c, s.g, 24 + 12 * j, 34, fury=0.35 + 0.65 * k, flash=0.5 * j, s=1.35 + 0.18 * n); s.foe(72, 32, *hs, r=9)
    for i, h in enumerate(hs): s.hit(h, 62, 33, 'fire', 11 + 5 * i, 10 + 6 * i, 14 + 5 * i, i, 1 + i); s.num('+%d' % (i + 1), 72, 11, h, hs[i + 1] if i < 2 else 21, 2, 'fire')


@art('wr_pisoton', 'canyon', 11, 'orange', 'gold')
def _(s):
    h = 9; k = s.go(6, h, lambda t: t * t) * (1 - s.go(16, 23)); s.put(BOOT, 42, -18 + 44 * k - 4 * s.hold(1, 5, 6, 7), 1.5); s.shadow(46, 54, 12 + 12 * k, 0.8)
    for i in range(3):
        a = (s.f - h - i * 1.5) / 7.0
        if 0 <= a <= 1: s.ring(46, 54, 12 + a * 40, 'orange', 1 - a, 1.8 - a, 0.24)
    for i, x in enumerate((12, 26, 72, 82)): b = s.f - h - 1; s.foe(x, 46 - (abs(math.sin(min(1.0, b / 7.0) * math.pi)) * (16 - i * 2) if 0 <= b < 8 else 0), h + 1, r=5.5)
    s.hit(h, 46, 52, 'orange', 22, 26, 30, 1, 4)
    for i in range(6): s.c.put(s.c.line(46, 55, 46 + (i - 2.5) * 16, 63), PAL['fire'][1], s.hold(h, h + 1, 16, 22)) if i % 5 else None
    s.smoke(h, 30, 54, 5, 9, 1.1, 9, 3); s.smoke(h, 62, 54, 5, 9, 1.1, 9, 4)


@art('wr_piel_de_gigante', 'mountainside', 14, 'green', 'steel')
def _(s):
    k = 0.8 + 0.3 * s.hold(2, 9, 19, 23); s.shadow(38, 58, 24 * k)
    s.put('P stone 4,10 10,3 22,3 28,10 26,22 20,30 12,30 6,22; P grey 0,8 7,4 8,14 2,16; P grey 32,8 25,4 24,14 30,16; l black 16,4 15,14 18,20 15,29 .5; l black 9,12 15,14 23,11 .5; l black 9,22 18,20 24,23 .5; p green 10,3 15,3 12,7; p green 24,20 26,21 22,26; H red 16,13 .7', 38, 34, 1.65 * k, glow='green', gain=0.1 + 0.2 * s.pop(9, 6))
    for i, h in enumerate((11, 15)):
        u = (s.f - h + 4) / 4.0; y = 22 + i * 16
        if 0 <= u <= 1: arrow_w(s.c, s.g, lerp(98, 60, u), y, math.pi)
        elif 1 < u < 2.6: s.put('L wood 4,16 26,16 .8; P steel 2,16 7,12 7,20', 62 + (u - 1) * 14, y + (u - 1) ** 2 * 18, 0.8, u * 4)
        s.hit(h, 58, y, 'steel', 12, 10, 14, i, 1)
    s.ward(38, 34, 25 * k, 0.6 * s.hold(10, 12, 18, 22)); s.up(5, 74, 50, 'green', 3, 8)


@art('wr_armeria', 'armory', 12, 'gold', 'steel')
def _(s):
    s.put('R wood 0,2 32,4; R wood 0,24 32,26; R wood 1,0 3,32; R wood 29,0 31,32', 26, 30, 1.35)
    for i, (t, x) in enumerate(((BLADE, 14), (AXE, 26), ('L wood 16,-6 16,34 1.1; P steel 16,-16 21,-6 16,-2 11,-6; l white 15,-13 14,-7 .5; r gold 13,-3 18,-1', 38))):
        h = 1 + i * 8; u = s.go(h, h + 3) * (1 - s.go(h + 5, h + 7)); s.put(t, lerp(x, 68, u), lerp(32, 32, u) - 5 * math.sin(u * math.pi), 0.68 + 0.32 * u, 0.35 * u, glow='gold', gain=0.4 * u); s.hit(h + 3, 68, 32, 'gold', 15, 12, 22, i)
    s.glow(68, 32, 26, 'gold', 0.35); s.ring(68, 34, 19 + s.wave(1), 'gold', 0.5, 0.6); s.num('0', 82, 54, 0, 24, 2, 'cyan')


@art('wr_muro_de_hierro', 'wall_walk', 13, 'steel', 'red')
def _(s):
    hs = (6, 12, 18)
    for i, x in enumerate((24, 44, 64)): j = s.pop(hs[i], 3); s.put('P iron 2,2 30,2 30,34 2,34; r steel 2,2 30,4; r steel 2,18 30,20; e steel 6,8 1.4; e steel 26,8 1.4; e steel 6,26 1.4; e steel 26,26 1.4; l grey 9,6 9,15 .5; P steel 12,8 20,8 20,14 16,18 12,14; l white 4,3 4,33 .5', x, 38 + j, 0.72, flash=0.35 * j)
    for i, h in enumerate(hs):
        x = 24 + i * 20; k = s.go(h - 4, h, lambda t: t * t) * (1 - s.go(h + 2, h + 6)); s.put(AXE, x + 6, -16 + 26 * k, 0.6, 2.7 + 0.5 * k); s.hit(h, x, 25, 'fire', 14, 14, 16, i, 2); s.up(h + 1, x, 34, 'red', 2, 7)


@art('wr_muralla_de_espejos', 'blue_sanctum', 12, 'cyan', 'gold')
def _(s):
    h = 10; s.foe(74, 16, h + 3, r=8); g = s.hold(3, 7, 18, 23)
    for i, x in enumerate((20, 40, 60)): s.put('P gold 5,-2 27,-2 27,17 16,31 5,17; P ice 8,1 24,1 24,16 16,27 8,16; p white 10,3 16,3 9,14; p white 19,3 21,3 11,18 10,16; e cyan 19,19 2', x, 42 + 1.5 * s.wave(1, i * 0.3), 0.9 + 0.08 * s.pop(7 + i, 4), glow='cyan', gain=0.1 + 0.25 * g)
    s.gather(2, 6, 40, 40, 'cyan', 18, 28); s.ward(40, 40, 25, 0.8 * s.hold(5, 7, 10, 14)); u = min(1.0, (s.f - h) / 3.0)
    if h <= s.f < h + 6: s.ray(40, 36, lerp(40, 74, u), lerp(36, 16, u), 3.4 * (1 - (s.f - h) / 7.0), 'cyan')
    s.hit(h, 40, 36, 'cyan', 14, 12, 18); s.hit(h + 3, 74, 16, 'cyan', 18, 18, 20, 3, 2)


@art('wr_tensar_el_arco', 'rampart_night', 15, 'gold', 'cyan')
def _(s):
    k = s.go(1, 16) * (1 - s.go(20, 23)); x, y = 46, 32; pull = 17 * k; tip = 3.5 * k
    s.put('A wood 4,16 21 -58,58 1.5; A gold 4,16 21 -9,9 2.2', x - 2 - tip, y, 1.15, w=1 - 0.12 * k)
    for sg in (-1, 1): s.c.put(s.c.line(x + 1 - tip - 2, y + sg * 21, x - 4 - pull, y), (0.95, 0.9, 0.75, 1))
    s.put('L wood -8,16 26,16 .8; P steel 25,11 36,16 25,21 28,16; P red -9,12 -3,12 0,16 -3,20 -9,20 -6,16', x + 4 - pull, y, 1.0, glow='gold', gain=0.5 * k); ax = x + 23 - pull
    charge(s.c, s.g, ax, y, 1 + 7.5 * k, s.t, 1.0 + 0.5 * s.wave(6)) if k > 0.08 else None
    for i in range(3): s.gather(2 + i * 5, 5, ax, y, 'gold', 16, 24, i)
    s.hit(16, ax, y, 'gold', 17, 14, 22); s.put('L white 14,16 20,16 .8', x - 6 - pull, y, 0.8)


@art('wr_catapulta', 'siege_night', 14, 'fire', 'gold')
def _(s):
    h = 13; k = s.go(6, 8, lambda t: t * t) * (1 - s.go(17, 23)); s.put('P wood 2,24 30,24 32,28 0,28; E wood 6,30 4; E wood 26,30 4; e iron 6,30 1.4; e iron 26,30 1.4; L wood 10,24 16,10 1.2; L wood 22,24 16,10 1.2', 22, 42, 1.1)
    a = -1.15 + 1.5 * k; tx, ty = 22 + math.sin(a) * 25, 36 - math.cos(a) * 25; s.put('L wood 16,16 16,-6 1.3; E iron 16,-7 4,2.4', 22, 36, 1.05, a)
    if s.f < 8: charge(s.c, s.g, tx, ty - 3, 3 + 3 * s.go(0, 5), s.t)
    u = (s.f - 8) / 5.0
    if 0 <= u <= 1: x, y = lerp(26, 68, u), lerp(8, 44, u) - math.sin(u * math.pi) * 16; s.trail(26, 8, 68, 44, u, 'fire', 7, 3, 16); charge(s.c, s.g, x, y, 6, s.t)
    for i, x in enumerate((56, 70, 82)): s.foe(x, 48 - (i % 2) * 8, h + i % 2, r=5.5)
    s.hit(h, 68, 44, 'fire', 24, 30, 32, 2, 4); s.hit(h + 2, 58, 48, 'gold', 14, 12, 18, 3); s.hit(h + 2, 80, 46, 'gold', 14, 12, 18, 4); s.smoke(h, 68, 40, 6, 9, 1.2, 9, 1)


@art('wr_mil_heridas', 'blood_moon', 12, 'red', 'orange')
def _(s):
    h = 11; s.foe(70, 30, h, r=10); k = s.go(7, h) * (1 - s.go(16, 23)); n = 7
    for i in range(n):
        a = s.t * 2 * math.pi + i * 2 * math.pi / n; r = 20 * (1 - 0.75 * s.hold(5, 9, 15, 22)); wound(s.c, s.g, 28 + math.cos(a) * r, 34 + math.sin(a) * r * 0.9, 0.62, a + 0.5, lit=0.5)
    s.put(BLADE.replace('steel', 'red').replace('white', 'orange') if s.on(8, 19) else BLADE, 28 + 24 * k, 38 - 5 * k, 1.15, 0.2 + 1.25 * k, glow='red', gain=0.2 + 0.6 * s.hold(6, 9, 15, 20))
    for i in range(6): s.slash(h + i % 3, 70 + (i % 3 - 1) * 6, 30 + (i // 2 - 1) * 8, (0.6, -0.7, 0.1, -0.3, 1.0, -1.1)[i], 16, 2.2, 'red', 4)
    s.hit(h, 70, 30, 'red', 21, 22, 24, 2, 3); s.hit(8, 28, 32, 'red', 13, 12, 18)


@art('wr_sangre_llama_a_sangre', 'blood_crypt', 10, 'red', 'wine')
def _(s):
    h = 8; s.foe(74, 26, h, r=8); fwd = s.go(3, h, lambda t: t * t); back = s.go(h, 17); u = fwd - back; bow = 13 * math.sin(min(1.0, back) * math.pi)
    x, y = lerp(22, 70, u), lerp(38, 27, u) + bow; s.put('P red 14,-6 16,-10 18,-6 18.6,16 13.4,16; l orange 15,-5 15,14 .6; P gold 9,16 23,16 22,19 10,19; L dark 16,20 16,26 1.3; T red 16,31 1.6', x, y, 1.0, 1.2 + (back * 2 * math.pi if back < 1 else 0), glow='red', gain=0.4)
    for i in range(9): q = i / 8.0; s.put('t red 16,16 4', lerp(26, 70, q), lerp(42, 27, q) + 13 * math.sin(q * math.pi) * (1 if back > 0 else 0.15), 0.32 * s.hold(3, 6, 18, 23), glow='red')
    s.hit(h, 72, 26, 'red', 18, 18, 20, 1, 2); s.hit(17, 22, 38, 'red', 12, 10, 16, 3)
    for r in range(2): a = (s.f - 17 - r * 2) / 6.0; 0 <= a <= 1 and s.ring(22, 54, 5 + a * 18, 'red', 1 - a, 0.9, 0.25)
    life_heart(s.c, s.g, 10, 14, 0.85 + 0.12 * s.pop(3, 3) + 0.12 * s.pop(17, 3), 0.7)


@art('wr_motor_de_sangre', room('#14080e', '#2c0e16', '#48141c', '#170a10'), 13, 'red', 'cyan')
def _(s):
    p = s.t * 4 * math.pi; s.put('P iron 2,14 30,14 32,30 0,30; r steel 2,15 30,16; e steel 4,20 1; e steel 28,20 1; e steel 4,27 1; e steel 28,27 1; R brass 11,19 21,27; r red 12,20 20,26', 40, 42, 1.5, glow='red', gain=0.08)
    for i in range(3): d = math.sin(p + i * 2.1) * 4.5; s.put('R steel 13,2 19,22; r red 14,8 18,22; R iron 11,-1 21,3; l white 14,3 14,20 .5', 26 + i * 14, 24 + d, 0.8); s.sparks(i * 4 + 2, 26 + i * 14, 20, 'red', 7, (0.6, 1.8), 5, i, -0.04); s.sparks(i * 4 + 14, 26 + i * 14, 20, 'red', 7, (0.6, 1.8), 5, i, -0.04)
    life_heart(s.c, s.g, 40, 45, 0.95 + 0.13 * abs(math.sin(p)), 1.0, beat=0.3); s.put('L brass 0,16 0,28 14,28 1.6', 72, 34, 0.9)
    for h in (6, 18): u = (s.f - h) / 6.0; 0 <= u <= 1 and s.card(68 + u * 10, 40 - math.sin(u * math.pi * 0.7) * 26, 'attack', 0.8, u * 2, 1 - max(0.0, u - 0.7) * 3)
    u = (s.f - 12) / 7.0; 0 <= u <= 1 and s.mana(66 + u * 14, 40 - math.sin(u * math.pi * 0.75) * 30, 2.6); s.smoke(3, 12, 26, 4, 8, 1.0, 3, 2, 'grey'); s.smoke(15, 12, 26, 4, 8, 1.0, 3, 3, 'grey')


@art('wr_las_ocho_puertas', room('#0c0610', '#240a18', '#4a101c', '#14080e', 56), 16, 'fire', 'red')
def _(s):
    n = min(8, max(0, (s.f - 1) // 2 + 1)) if s.f < 20 else max(0, 8 - (s.f - 19) * 2); k = n / 8.0; s.glow(44, 32, 16 + 34 * k, 'fire', 0.25 + 0.75 * k)
    for i in range(4, 0, -1): r = 7 + i * 7; o = max(0.0, min(1.0, n / 2.0 - (4 - i))); [s.put(f'P {"red" if o > 0.5 else "iron"} 2,0 16,0 16,32 2,32; r gold 13,14 15,18; l gold 4,3 14,3 .7; l gold 4,29 14,29 .7' if sx < 0 else f'P {"red" if o > 0.5 else "iron"} 16,0 30,0 30,32 16,32; r gold 17,14 19,18; l gold 18,3 28,3 .7; l gold 18,29 28,29 .7', 44 + sx * r * o * 0.9, 32, 0.32 + i * 0.3, a=1 - 0.75 * o) for sx in (-1, 1)] if o < 0.98 else None
    s.put('T fire 16,20 7; t yellow 16,21 4; t white 16,22 2', 44, 32, (0.4 + 1.1 * k) * (1 + 0.06 * s.wave(6)), glow='fire', gain=0.5)
    for i in range(8): a = -math.pi / 2 + i * math.pi / 4; s.put('E %s 16,16 7' % ('fire' if i < n else 'dark'), 44 + math.cos(a) * 36, 32 + math.sin(a) * 26, 0.42, glow='fire' if i < n else None, gain=0.8)
    for i in range(8): s.sparks(1 + i * 2, 44, 32, 'fire', 6 + i, (0.8, 2.2 + i * 0.2), 5, i, -0.05)
    s.hit(15, 44, 32, 'fire', 26, 26, 38, 9, 3)


@art('wr_mil_punos', 'arena_night', 11, 'fire', 'orange')
def _(s):
    s.foe(72, 32, *range(1, 24, 2), r=10)
    for i in range(12):
        born = i * 2; a = (s.f - born) % 24; y = (32, 20, 44, 27, 38, 16, 49, 32, 23, 41, 30, 36)[i]
        if a < 5: u = min(1.0, a / 1.6); gauntlet(s.c, s.g, lerp(8 + (i * 7) % 12, 50 + (i * 5) % 7, u) - max(0, a - 2) * 7, y, fury=0.6, flash=0.4 * (a == 1), s=0.85 - 0.05 * (i % 3)); a <= 2 and s.put('L fire 0,16 26,16 1.4', lerp(0, 34, u), y, 0.8, a=0.7, glow='orange')
        s.hit((born + 1) % 24, 66, y, 'fire', 9 + (i % 3) * 3, 6, 11, i, i % 4 == 0)
