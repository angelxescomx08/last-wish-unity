"""Animated pixel-art illustrations for the third lot of cards, third part: the Mage's (Domain LegendContent; 88x64, 24 frames at 12 fps, seamless loop). The words of the drawings are in legend_kit.py."""
import math

from legend_kit import Gallery, room, lerp, ease_out, PAL, light
from rogue_art import K
from mage_art import flame, sparks
from mage_pool_art import elem_glyph, bolt_lightning, reaction_burst, ELEM
from mage_pool_art_2 import tornado, bubble
from mage_pool_art_3 import updraft
from strategy_art import clock, leaf
from strategy_art_2 import ice_block, icicle, red_drop

art = Gallery(); CARDS, render = art.CARDS, art.render
KINDS = ('fire', 'water', 'earth', 'air'); INKS = ('fire', 'blue', 'orange', 'teal')

WAND = 'L choc 5,29 20,12 1.3; L gold 4,30 7,27 1.6; l wood 8,25 18,14 .4'
MOON = 'E yellow 16,16 12; e straw 11,12 2.6; e straw 19,20 3.4; e straw 21,10 1.8; e white 9,9 1.8; e straw 11,21 1.4'
DRAGON = 'P red 0,12 8,2 18,2 24,7 33,9 34,14 22,16 12,20 12,30 0,30; P wine 14,17 22,17 32,17 30,21 18,23 12,21; P bone 9,3 2,-6 14,1; P bone 14,2 11,-5 19,1; e yellow 18,8 2; e ink 18.6,8 .9; r white 27,14 28,16; r white 23,15 24,17; r white 26,17 27,18; e wine 31,10.6 .9; l orange 1,16 9,16 .8; l orange 1,21 9,21 .8; l orange 1,26 9,26 .8; p orange 0,10 7,3 5,10'


@art('mg_escudo_de_rocio', 'swamp', 11, 'cyan', 'blue')
def _(s):
    y = 32 + s.wave(1); k = s.hold(4, 9, 19, 23); s.glow(44, y, 30, 'blue', 0.25 + 0.3 * k); s.put('P blue 4,3 28,3 28,17 16,31 4,17; P cyan 8,6 24,6 24,16 16,26 8,16; p white 10,8 14,8 11,17; T blue 16,18 4.4; t white 15,17 1.6', 44, y, 1.5 + 0.06 * s.pop(9, 4), glow='cyan', gain=0.12 + 0.25 * k)
    for i in range(9):
        a = (s.t * 1 + i / 9.0) % 1; q = i * 2.4; x = 44 + math.cos(q) * 24 * (1 - 0.2 * a); yy = y - 24 + a * 52; s.put('T cyan 16,18 5; t white 15,18 2', x, yy, 0.34 * min(1.0, a * 5) * min(1.0, (1 - a) * 5), glow='cyan', gain=0.4)
    s.hit(9, 44, y, 'cyan', 15, 14, 26); s.ward(44, y, 25, s.hold(9, 11, 18, 22)); [elem_glyph(s.c, s.g, 76, 22 + i * 14, 'water', 1.1 * s.hold(11 + i * 2, 13 + i * 2, 20, 23), t=s.t) for i in range(2)]


@art('mg_dardo_certero', 'night_badlands', 11, 'cyan', 'purple')
def _(s):
    h = 9; s.put('E white 16,16 14; E red 16,16 11; E white 16,16 7.6; E red 16,16 4.4; e yellow 16,16 1.6', 66, 31, 1.15 * (1 + 0.05 * s.pop(h, 4)), w=0.55); u = (s.f - 4) / 5.0; k = s.hold(0, 4, 20, 23)
    x = lerp(16, 60, max(0.0, min(1.0, u))) if s.f < 20 else 16
    if 0 <= u <= 1.2: s.trail(16, 31, 60, 31, u, 'cyan', 7, 2.4)
    s.put('L gold 4,16 24,16 1; P cyan 23,11 33,16 23,21; P purple 2,10 9,10 12,16 9,22 2,22 5,16; l white 24,15 30,16 .5', x - 6 + 0.8 * s.wave(6) * s.pop(h, 6), 31, 0.95, glow='cyan', gain=0.35, a=1.0 if s.f < 20 else s.go(20, 23)); s.hit(h, 62, 31, 'cyan', 20, 18, 22, 1, 2); s.gather(0, 4, 24, 31, 'cyan', 12, 18)
    s.card(28, 46 - 6 * s.go(12, 15), 'power', 0.9 * s.hold(11, 14, 20, 23), -0.12)


@art('mg_manto_de_brasas', 'blood_moor', 13, 'fire', 'orange')
def _(s):
    y = 32; b = s.wave(1); s.put(f'P red 12,2 20,2 26,12 {30 + b:.1f},28 24,26 {20 + b:.1f},31 16,27 {12 + b:.1f},31 8,26 {2 + b:.1f},28 6,12; p wine 14,3 18,3 20,14 18,26 14,26 12,14; O gold 16,4 3.4 1; l fire 7,24 10,13 .6; l fire 25,24 22,13 .6; e yellow 16,4 1.4', 30, y, 1.45, glow='fire', gain=0.18)
    for i in range(6): flame(s.c, s.g, 13 + i * 7, 57, 11 + 4 * (i % 2) + 5 * s.pop(9, 6), 5, s.t, i * 0.21)
    for i, yy in enumerate((16, 34, 50)): s.foe(74 - (i % 2) * 8, yy, 12 + i, r=6); s.trail(44, 34, 74 - (i % 2) * 8, yy, (s.f - 9 - i) / 3.0, 'fire', 6, 2.2, 6); s.hit(12 + i, 74 - (i % 2) * 8, yy, 'fire', 12, 10, 13, i); s.f in range(13 + i, 22) and flame(s.c, s.g, 74 - (i % 2) * 8, yy + 5, 9, 4, s.t, i * 0.4)
    s.ward(30, y, 20, s.hold(7, 9, 15, 20))


@art('mg_soplo_helado', 'snowy_pass', 13, 'ice', 'blue')
def _(s):
    k = s.hold(3, 7, 15, 20); s.put('E ice 16,16 12,11; e white 11,11 4,3; E white 9,14 2,2.6; e ink 9,14.4 1.2; E white 17,14 2,2.6; e ink 17.6,14.4 1.2; E navy 22,21 3.4,4' + ('; P white 6,6 2,1 11,5; P white 14,5 17,-1 21,6'), 18, 32, 1.15, 0.05 * s.wave(2))
    for i in range(26):
        a = ((s.f * 1.0 / 8) + i * 0.137) % 1; q = 0.55 * math.sin(i * 7.1); x = 26 + a * 56; y = 36 + math.sin(q) * a * 26
        if k > 0.1 and (i / 26.0) < k: s.put('L white 16,8 16,24 1.6; L white 9,12 23,20 1.6; L white 9,20 23,12 1.6' if i % 3 == 0 else 'e ice 16,16 6', x, y, 0.2 + 0.12 * a, a * 5, a=1 - a * 0.6, glow='ice', gain=0.7)
    s.foe(72, 34, 9, r=9); g = s.hold(9, 14, 19, 23); g > 0.05 and ice_block(s.c, s.g, 72, 34, 12.5 * g, s.f, 0.85); s.hit(14, 72, 34, 'ice', 15, 14, 20)
    for i in range(3): elem_glyph(s.c, s.g, 58 + i * 11, 57, 'water', 0.9 * s.hold(11 + i, 13 + i, 20, 23), t=s.t)


@art('mg_varita_de_feria', 'theatre', 14, 'pink', 'yellow')
def _(s):
    spin = s.go(2, 13, ease_out) * 2 * math.pi * 2; h = 13; s.put('L choc 16,16 16,34 1.6', 52, 34, 1.2); s.put('E gold 16,16 14; E dark 16,16 12', 52, 27, 1.45)
    for i, (t, p) in enumerate((('P steel 14,3 18,3 18,20 14,20; r gold 10,20 22,22; r choc 15,23 17,28', 'red'), ('P blue 7,5 25,5 25,17 16,28 7,17', 'navy'), ('T cyan 16,19 7; t white 14,18 2.6', 'purple'), ('P paper 9,5 23,5 23,27 9,27; e red 16,16 4', 'green'))):
        a = spin + i * math.pi / 2; x, y = 52 + math.cos(a - math.pi / 2) * 10.5, 27 + math.sin(a - math.pi / 2) * 10.5; s.put(f'e {p} 16,16 15', x, y, 0.42); s.put(t, x, y, 0.38, 0, glow='yellow' if i == 0 and s.f >= h else None, gain=0.6)
    s.put('P red 11,-2 21,-2 16,7', 52, 14, 0.75); s.hit(h, 52, 17, 'pink', 17, 18, 24, 2, 1); s.put(WAND, 15, 42, 1.0, -0.25 * s.hold(0, 3, 3, 5)); s.star(20, 36, 6 + 4 * s.pop(2, 4), 'yellow')
    for i in range(12): a = (s.f - h) / 9.0; 0 <= a <= 1 and s.put('r %s 13,14 19,18' % ('pink', 'yellow', 'cyan', 'lime')[i % 4], 52 + math.cos(i * 2.4) * (10 + a * 34), 20 + math.sin(i * 2.4) * 14 * a + a * a * 34, 0.5, a * 9 + i)


@art('mg_despertador', 'attic_room', 12, 'yellow', 'cyan')
def _(s):
    r = s.hold(8, 9, 15, 17); j = (s.f % 2 * 2 - 1) * 1.6 * r
    s.put('E gold 8,5 5,4; E gold 24,5 5,4; L steel 16,3 16,0 1; L iron 16,0 19,-1 1; L red 7,28 4,33 1.4; L red 25,28 28,33 1.4; E red 16,18 13; E paper 16,18 10; e ink 16,10 .9; e ink 24,18 .9; e ink 16,26 .9; e ink 8,18 .9', 36 + j, 31, 1.45, 0.08 * j); s.put('L dark 16,16 16,8 .9; L red 16,16 20,18 .9; e gold 16,16 1.6', 36 + j, 34, 1.45, 0 if s.f >= 8 and s.f < 22 else -0.52 * (1 - s.go(0, 8, lambda t: t)))
    for sg in (-1, 1):
        for i in range(2): a = ((s.f - 8) / 4.0 + i * 0.5) % 1; r > 0.2 and s.put('A yellow 16,16 9 -50,50 1.3', 36 + sg * (22 + a * 10), 16 - a * 4, 0.6 + a * 0.6, -0.5 * sg if sg > 0 else math.pi + 0.5, a=1 - a, glow='yellow')
    s.hit(8, 36, 14, 'yellow', 14, 12, 20); u = s.go(10, 14, ease_out); s.mana(lerp(44, 73, u), lerp(30, 24, u) - math.sin(u * math.pi) * 8, 3.2 * s.hold(9, 12, 20, 23)); s.card(74, 47, 'skill', 0.95 * s.hold(12, 15, 20, 23), 0.12)


@art('mg_guerra_de_nieve', 'frozen_lake', 13, 'ice', 'blue')
def _(s):
    hs = (7, 12, 17); s.foe(70, 28, *hs, r=9); s.put('P white 2,30 6,22 13,19 20,21 27,20 32,30; p ice 4,30 12,24 22,26 30,30; E white 9,16 5; E white 20,17 4.6; E white 14.6,9 4.6; e ice 11,18 2', 18, 44, 1.1)
    for i, h in enumerate(hs):
        u = (s.f - h + 5) / 5.0
        if 0 <= u <= 1: x, y = lerp(18, 68, u), lerp(34, 28, u) - math.sin(u * math.pi) * (18 - 5 * i); s.trail(18, 34, 68, 28, u, 'ice', 6, 2, 18 - 5 * i); s.put('E white 16,16 9; e ice 19,19 5; e white 13,13 3', x, y, 0.72 + 0.12 * i, u * 6)
        s.hit(h, 68, 28, 'ice', 14 + 2 * i, 16, 18, i, 1); s.smoke(h, 68, 28, 4, 6, 0.8, 7, i, 'white'); elem_glyph(s.c, s.g, 58 + i * 12, 50, 'water', 1.0 * s.hold(h + 1, h + 3, 21, 23), t=s.t)


@art('mg_aliento_de_dragon', 'burning_ruins', 13, 'fire', 'red')
def _(s):
    k = s.hold(6, 10, 17, 21); b = s.hold(1, 5, 6, 8); s.put(DRAGON, 18 - 4 * b + 3 * k, 27 - 3 * b, 1.3, -0.22 * b + 0.12 * k)
    for i in range(44):
        a = ((s.f / 7.0) + i * 0.1618) % 1; q = math.sin(i * 12.9) * 0.42
        if i / 44.0 < k and s.f >= 6: x = 40 + a * 54; y = 25 + q * a * 40 + a * a * 14; r = 1.6 + a * 6.5; m = s.c.disc(x, y, r); s.c.put(m, PAL['fire'][0 if a > 0.7 else 1 if a > 0.4 else 2], 1 - a * 0.55); s.c.put(s.c.disc(x, y, r * 0.5), PAL['fire'][1 if a > 0.6 else 3], 1 - a * 0.5); s.g.add(m, light('fire'), 0.32 * (1 - a * 0.5))
    for i, y in enumerate((18, 36, 52)): s.foe(78 - (i % 2) * 8, y, 10 + i, 14 + i, r=6); s.hit(10 + i, 78 - (i % 2) * 8, y, 'fire', 13, 10, 14, i, 1); s.f in range(18, 23) and flame(s.c, s.g, 78 - (i % 2) * 8, y + 5, 9, 4, s.t, i * 0.4)
    s.gather(1, 5, 38, 24, 'fire', 16, 24)


@art('mg_viento_de_cola', 'windy_heath', 11, 'teal', 'white')
def _(s):
    for i in range(7): a = (s.t * 2 + i * 0.23) % 1; s.put('L white 0,16 14,14 28,16 .9; A white 28,12 4 -90,150 .9', -14 + a * 116, 8 + i * 8 + 3 * math.sin(a * 6 + i), 0.55, a=0.75 * math.sin(a * math.pi), glow='teal')
    y = 28 + 4 * s.wave(1); t = 0.12 * s.wave(1, 0.2); s.put('P red 16,0 28,14 16,34 4,14; p orange 16,0 16,14 4,14; p yellow 16,14 16,34 4,14; l choc 16,0 16,34 .6; l choc 4,14 28,14 .6', 46, y, 0.95, 0.75 + t)
    px, py = 30, y + 13
    for i in range(7): x, yy = 30 - i * 4.6, y + 13 + math.sin(s.t * 4 * math.pi - i * 0.8) * 3 + i * 0.6; s.c.put(s.c.line(px, py, x, yy), K['white']); px, py = x, yy; i % 2 and s.put('P cyan 8,10 16,16 8,22; P cyan 24,10 16,16 24,22', x, yy, 0.32, s.f * 0.2)
    u = s.hold(6, 11, 20, 23); s.card(lerp(60, 74, u), lerp(50, 40, u), 'skill', 0.95 * u, 0.2 * s.wave(1)); s.hit(10, 74, 41, 'teal', 10, 8, 14)


@art('mg_reflejo_arcano', 'mirror_hall', 12, 'teal', 'purple')
def _(s):
    h = 10; s.put('P gold 4,2 28,2 30,16 28,30 4,30 2,16; P purple 6,4 26,4 28,16 26,28 6,28 4,16; P teal 8,6 24,6 25,16 24,26 8,26 7,16; p white 10,8 15,8 9,18; p white 18,8 20,8 10,24 9,22', 32, 32, 1.45, w=0.72, glow='teal', gain=0.1 + 0.35 * s.pop(h, 7)); u = (s.f - 4) / 6.0; v = (s.f - h) / 5.0
    if 0 <= u <= 1: s.trail(90, 8, 40, 32, u, 'red', 7, 2.6)
    if 0 <= v <= 1.3: s.trail(40, 32, 90, 54, v, 'teal', 8, 3); s.ray(40, 32, lerp(40, 90, min(1, v)), lerp(32, 54, min(1, v)), 1.8 * (1 - v * 0.7), 'teal', 0.9)
    s.hit(h, 41, 32, 'teal', 19, 16, 24, 1, 1); s.ward(32, 32, 24, s.hold(h, h + 2, 17, 21)); tornado(s.c, s.g, 70, 50, 0.9 * s.hold(12, 15, 20, 23), s.t, 0.55) if 12 <= s.f < 23 else None


@art('mg_estaca_de_roca', 'quarry', 11, 'orange', 'gold')
def _(s):
    h = 9; up = s.go(6, h + 1, ease_out) * (1 - s.go(18, 23)); lift = 13 * s.hold(h, h + 2, h + 4, h + 9)
    for i, (dx, k, d) in enumerate(((-15, 0.62, 2), (15, 0.7, 1), (-6, 0.95, 0), (4, 1.35, 0))): q = s.go(6 + d, h + 1 + d, ease_out) * (1 - s.go(18, 23)); s.put('P stone 10,34 13,14 17,-4 20,12 24,34; p grey 13,14 17,-4 16,34 12,34; p orange 17,8 19,18 16,24; l yellow 17,10 18,20 .5', 50 + dx, 60 - 30 * k * q + 16 * (1 - q), k * 1.25, (dx) * 0.012, a=1 if q > 0.04 else 0, glow='orange', gain=0.12)
    s.foe(54, 30 - lift, h, r=9); s.hit(h, 53, 30, 'orange', 21, 22, 24, 1, 3); s.smoke(7, 44, 54, 5, 8, 1.0, 9, 2); s.smoke(h, 62, 54, 5, 8, 1.0, 9, 3)
    for i in range(3): elem_glyph(s.c, s.g, 12, 16 + i * 14, 'earth', 1.0 * s.hold(1 + i, 3 + i, 20, 23), t=s.t)


@art('mg_esfera_en_espiral', 'windy_heath', 12, 'teal', 'green')
def _(s):
    h = 11; k = s.go(0, 7); go = s.go(7, h, lambda t: t * t) * (1 - s.go(18, 23)); x, y = 24 + 36 * go, 32; r = (4 + 9 * k) * (1 - 0.6 * s.go(18, 23)); s.foe(74, 32, h, 13, 15, r=9)
    s.glow(x, y, r + 16, 'teal', 0.6); s.c.put(s.c.disc(x, y, r + 1), PAL['teal'][0]); s.c.put(s.c.disc(x, y, r), PAL['teal'][1]); s.g.add(s.c.disc(x, y, r), light('teal'), 0.35)
    for i in range(3): s.put('L white 16,16 19,11 25,10 29,15 1.5', x, y, r / 13.5, s.t * 8 * math.pi + i * 2.094, glow='white', gain=0.5)
    for i in range(3): s.put('A green 16,16 14 0,110 1', x, y, r / 11.0 + 0.1 * i, -s.t * 6 * math.pi + i * 2.1, w=1, a=0.85, glow='green')
    s.c.put(s.c.disc(x, y, r * 0.26), K['white']); s.gather(1, 6, x, y, 'teal', 18, 26)
    for q in (h, 13, 15): s.hit(q, 70, 32, 'teal', 17, 14, 22, q, 1 + (q == 15))


@art('mg_sucesion', 'arcane_chamber', 16, 'gold', 'purple')
def _(s):
    n = min(6, 1 + s.f // 3) if s.f < 21 else 5 - 2 * (s.f - 21); squares = ((52, 37, 5, '1'), (57, 37, 5, '1'), (52, 42, 10, '2'), (62, 37, 15, '3'), (52, 12, 25, '5'), (12, 12, 40, '8')); pals = ('white', 'yellow', 'orange', 'red', 'purple', 'blue')
    arcs = ((57, 42, 5, 180, 270), (57, 42, 5, 270, 360), (62, 42, 10, 90, 180), (62, 37, 15, 0, 90), (52, 37, 25, 270, 360), (52, 52, 40, 180, 270))
    for i in range(max(0, n)):
        x, y, z, v = squares[i]; q = s.pop(i * 3, 4); m = s.c.rect(x, y, x + z - 1, y + z - 1); inner = s.c.rect(x + 1, y + 1, x + z - 2, y + z - 2) if z > 5 else s.c.rect(x, y, x + z - 2, y + z - 2); s.c.put(m, PAL['ink'][0]); s.c.put(inner, PAL[pals[i]][0]); s.c.put(inner & (s.c.B < 0.5), PAL[pals[i]][1], 0.8); s.c.put(inner & ((s.c.x < x + 2) | (s.c.y < y + 2)), PAL[pals[i]][2]); s.g.add(inner, light(pals[i]), 0.06 + 0.8 * q)
        z > 9 and s.num(v, x + z / 2.0, y + z / 2.0, 0, 24, 1 if z < 16 else 2 if z < 30 else 4, pals[i])
    for i in range(max(0, n)):
        x, y, r, a0, a1 = arcs[i]; pts = [(x + math.cos(math.radians(a0 + (a1 - a0) * j / 14.0)) * r, y + math.sin(math.radians(a0 + (a1 - a0) * j / 14.0)) * r) for j in range(15)]
        for p, q in zip(pts, pts[1:]): m = s.c.line(*p, *q); s.c.put(m, K['white']); s.g.add(m, light('gold'), 0.9)
    s.hit(15, 32, 32, 'gold', 22, 20, 30, 1, 2); s.hit(12, 64, 24, 'purple', 12, 10, 16, 2)


@art('mg_segundero', 'clock_tower', 12, 'cyan', 'gold')
def _(s):
    clock(s.c, s.g, 40, 31, 25, 0.0, 0.0, glow=0.3); a = math.floor(s.f / 2.0) / 12.0 * 2 * math.pi; s.put('L red 16,20 16,-4 .9; E gold 16,16 2.2; E red 16,16 1.2', 40, 31, 1.0, a, glow='red', gain=0.35); x, y = 40 + math.sin(a) * 25, 31 - math.cos(a) * 25; s.f % 2 == 0 and s.sparks(s.f - 1, x, y, 'cyan', 5, (0.5, 1.5), 3, s.f)
    for h in (6, 18): u = (s.f - h) / 6.0; s.hit(h, 65, 31, 'cyan', 14, 12, 18); 0 <= u <= 1 and (s.mana(66 + u * 12, 30 - math.sin(u * math.pi) * 14, 3.0), s.card(70 + u * 6, 46 - math.sin(u * math.pi) * 6, 'skill', 0.85, 0.2 * u, 1 - max(0.0, u - 0.75) * 4))


@art('mg_pedir_la_luna', 'lake_night', 13, 'yellow', 'cyan')
def _(s):
    k = s.hold(4, 12, 18, 23); mx, my = 58, 6 + 17 * k; s.glow(mx, my, 34, 'yellow', 0.35 + 0.2 * k); s.put(MOON, mx, my, 1.25 + 0.15 * k, glow='yellow', gain=0.15); s.c.put(s.c.line(20, 52, mx - 10, my + 10), PAL['paper'][2]); s.c.put(s.c.line(20, 53, mx - 10, my + 11), PAL['paper'][0])
    s.put('A gold 16,16 6 100,360 1.4', mx - 9, my + 11, 0.7); s.put('P purple 4,20 12,8 20,8 26,18 24,32 6,32; P purple 10,8 12,-4 22,4 20,9; E skin 16,8 4; L purple 20,16 28,10 2; E skin 29,9 2', 14, 48 + 2 * s.wave(2) * k, 0.95)
    for i in range(6): a = (s.f - 10 - i * 1.3) / 6.0; 0 <= a <= 1 and s.mana(mx - 6 + i * 5, my + 12 + a * 30, 1.9 * (1 - 0.3 * a)); s.hit(12, mx, my, 'yellow', 16, 16, 28)
    for i in range(5): red_drop(s.c, s.g, 40 + i * 9, 57, 1.5, 0.4, s.hold(15 + i * 0.6, 17 + i * 0.6, 21, 23)) if s.f > 14 else None


@art('mg_flecha_de_estrellas', 'mountain_top', 11, 'yellow', 'pink')
def _(s):
    h = 11; k = s.go(0, 7) * (1 if s.f < 8 else 0); s.foe(76, 22, h, r=8); s.put('A yellow 4,16 19 -58,58 1.3; S yellow 23,16 4 4', 22, 36, 1.0, -0.28, w=1 - 0.15 * k, glow='yellow', gain=0.5)
    ux, uy = math.cos(-0.28), math.sin(-0.28); gx, gy = 10 - 9 * k * ux, 39 - 9 * k * uy
    for sg in (-1, 1): s.c.put(s.c.line(20 - 1 * ux + sg * 17 * -uy * 1.0, 36 + sg * 17 * ux * 1.0 - 1, gx + 6, gy), K['white'])
    u = (s.f - 8) / 3.0
    if u < 0: s.put('L pink 0,16 26,16 .9; S yellow 28,16 6', gx + 16 * ux + 3, gy + 16 * uy, 0.8 * min(1.0, 0.3 + k), -0.28, glow='yellow', gain=0.7)
    elif u <= 1.5: s.trail(24, 34, 76, 22, u, 'yellow', 9, 3.2); s.trail(24, 38, 76, 25, u - 0.15, 'pink', 7, 2); u <= 1 and s.put('S yellow 16,16 12', lerp(24, 76, u), lerp(34, 22, u), 0.6, u * 4, glow='yellow')
    s.hit(h, 74, 22, 'yellow', 22, 24, 26, 1, 2)
    for i in range(4): a = (s.f - h) / 8.0; 0 <= a <= 1 and s.put('S %s 16,16 9' % ('pink' if i % 2 else 'yellow'), 74 - a * (14 + i * 6), 22 + (i - 1.5) * 13 * a + a * a * 16, 0.4 * (1 - a * 0.6), a * 5 + i, glow='yellow')
    for i in range(3): s.card(14 + i * 15, 10, 'power', 0.62, 0.0, lit=0.3 + 0.6 * s.hold(1 + i * 2, 3 + i * 2, 9, 14)); s.trail(14 + i * 15, 14, 24, 34, (s.f - 1 - i * 2) / 4.0, 'pink', 5, 1.5)


@art('mg_masa_critica', 'arcane_hall', 13, 'pink', 'orange')
def _(s):
    h = 12; k = s.go(2, h - 1, lambda t: t * t); s.foe(44, 31, h, r=9) if s.f < 5 or s.f >= h - 1 else s.foe(44, 31, r=9)
    for i in range(12):
        a = i * math.pi / 6 + s.t * 2 * math.pi + k * 3; r = 27 * (1 - 0.86 * k); s.f < h and elem_glyph(s.c, s.g, 44 + math.cos(a) * r, 31 + math.sin(a) * r * 0.86, KINDS[i % 4], 1.0 - 0.3 * k, t=s.t)
        s.f >= 19 and elem_glyph(s.c, s.g, 44 + math.cos(a) * 27, 31 + math.sin(a) * 23, KINDS[i % 4], s.go(19, 23), t=s.t)
    if s.f < h: s.glow(44, 31, 10 + 24 * k, 'pink', k); s.c.put(s.c.disc(44, 31, 6 * k), K['white'])
    a = s.f - h
    if 0 <= a < 6: r = 8 + a * 6.5; m = s.c.disc(44, 31, r); s.c.put(m & ~s.c.disc(44, 31, r - 6), PAL['pink'][2], 1 - a / 7.0); s.c.put(s.c.disc(44, 31, r - 6), K['white'], 1 - a / 3.0) if a < 3 else None; s.g.add(m, light('pink'), 0.7 * (1 - a / 6.0))
    s.hit(h, 44, 31, 'pink', 30, 36, 42, 1, 4); [s.sparks(h, 44, 31, p, 10, (1.2, 3.4), 7, i, 0.02) for i, p in enumerate(INKS)]; s.smoke(h + 2, 44, 28, 6, 8, 1.3, 9, 1)


@art('mg_mil_pajaros', 'storm_sky', 13, 'cyan', 'white')
def _(s):
    hs = (11, 14, 17); s.foe(74, 32, *hs, r=9)
    for i in range(18):
        a = (s.f - (i * 0.79) % 13) / 9.0
        if not 0 <= a <= 1: continue
        y0 = 32 + math.sin(i * 5.3) * 30; x = lerp(-10, 72, a); y = lerp(y0, 32, a ** 1.6) + math.sin(a * 9 + i) * 2.5; w = 9 if (s.f + i) % 4 < 2 else -7; k = 0.62 - 0.2 * a
        s.put(f'P cyan 17,15 4,{15 - w} 10,17; P white 17,15 13,{15 - w * 1.5:.1f} 22,16; P white 6,17 20,14 27,15 31,17 26,18 14,20; p cyan 6,17 1,14 3,20; e ink 26.6,15.8 .8', x, y, k, 0.1 * math.sin(i), glow='cyan', gain=0.55)
    for i, h in enumerate(hs): h - 2 <= s.f <= h and bolt_lightning(s.c, s.g, 30, 10 + i * 20, 72, 32, 300 + s.f * 7 + i, 0.8, 0)
    for h in hs: s.hit(h, 74, 32, 'cyan', 16 + (h - 11), 14, 20, h, 1 + (h == 14))


@art('mg_invierno_sin_fin', 'blizzard_wall', 13, 'ice', 'blue')
def _(s):
    k = s.hold(3, 12, 18, 23)
    for i in range(6): icicle(s.c, s.g, 8 + i * 14.5, 6 + (13 + (i % 3) * 5) * k, 8 + 14 * k, 2.6 + (i % 2) * 1.2)
    leaf(s.c, s.g, 44, 34, 16, 16, days=None, lit=(), ringed=None); s.put('L ice 16,2 16,30 1.5; L ice 4,9 28,23 1.5; L ice 4,23 28,9 1.5; l ice 12,5 16,9 20,5 1; l ice 12,27 16,23 20,27 1', 44, 37, 0.82 + 0.1 * s.pop(12, 4), 0.26 * s.wave(1), glow='ice', gain=0.5)
    for i in range(22): a = (s.t + i * 0.317) % 1; s.put('e white 16,16 5', (i * 23 + a * 26) % 92, a * 70 - 3, 0.2 + 0.06 * (i % 3), a=0.95)
    for i, x in enumerate((13, 75)): s.foe(x, 46, 12 + i, r=6); s.hit(12 + i, x, 46, 'ice', 11, 10, 14, i); elem_glyph(s.c, s.g, x, 32, 'water', 1.1 * s.hold(13 + i, 15 + i, 20, 23), t=s.t)


@art('mg_reloj_parado', 'clock_tower', 13, 'gold', 'red')
def _(s):
    k = s.hold(6, 9, 18, 22); a = 0 if 7 <= s.f < 20 else (s.f / 7.0 - 1) * 1.2 if s.f < 7 else -1.2 * s.go(20, 24); clock(s.c, s.g, 28, 32, 20, a / 6.0, 0.0, glow=0.3 + 0.5 * k)
    s.put('L steel 16,-10 16,10 1.4; P steel 12,8 20,8 16,18; r gold 12,-10 20,-7', 40 - 10 * s.go(4, 7) + 10 * s.go(20, 23), 18 + 8 * s.go(4, 7) - 8 * s.go(20, 23), 0.8, 0.75); s.hit(7, 30, 30, 'gold', 15, 14, 22, 1, 1)
    for i in range(3):
        h = 10 + i * 2; y = 14 + i * 18; leaf(s.c, s.g, 68, y, 8, 7, days=None); s.put('E fire 16,16 6', 68, y + 1, 0.9 * s.hold(h, h + 1, 20, 23), glow='gold', gain=0.9); s.trail(42, 32, 66, y, (s.f - h + 3) / 3.0, 'gold', 5, 1.8); s.hit(h, 68, y, 'gold', 13, 10, 14, i)
    s.ward(28, 32, 22, 0.6 * k)


@art('mg_pozo_sin_fondo', 'ruined_temple', 14, 'cyan', 'purple')
def _(s):
    k = s.hold(11, 14, 18, 23); s.put('E stone 16,12 15,5; e black 16,12 11,3.2; P stone 1,13 31,13 29,28 3,28; l grey 1,18 31,18 .5; l grey 8,13 8,18 .5; l grey 20,13 20,18 .5; l grey 14,18 14,28 .5; l grey 26,18 26,28 .5', 44, 42, 1.25, keep=s.c.y >= 0); s.put('e cyan 16,12 9,2.6', 44, 42, 1.25, a=0.4 + 0.6 * k, glow='cyan', gain=1.0)
    for i in range(4): a = (s.f - i * 2.4) / 5.0; 0 <= a <= 1 and s.mana(44 + math.sin(i * 2.2) * 3, -4 + a * a * 40, 2.4)
    if k > 0.02: w = 9 * k; m = (abs(s.c.x - 44) < w * (0.7 + 0.3 * (37 - s.c.y) / 37.0)) & (s.c.y < 38); s.c.put(m, PAL['blue'][1], 0.8 * k); s.c.put(m & (abs(s.c.x - 44) < w * 0.6), PAL['cyan'][2], k); s.c.put(m & (abs(s.c.x - 44) < w * 0.28), K['white'], k); s.g.add(m, light('cyan'), 0.7 * k)
    for i, x in enumerate((10, 24, 64, 78)): s.foe(x, 48 - (i % 2) * 14, 14 + i % 2, r=5.5); s.trail(44, 4, x, 48 - (i % 2) * 14, (s.f - 11 - i % 2) / 3.0, 'cyan', 7, 2.2, 6); s.hit(14 + i % 2, x, 48 - (i % 2) * 14, 'cyan', 13, 10, 14, i, i == 0)


@art('mg_caja_paradoja', 'nebula', 12, 'purple', 'orange')
def _(s):
    y = 34 + s.wave(1); g = s.pop(4, 5) + s.pop(16, 5)
    for sx, p in ((-1, 'orange'), (1, 'purple')): x = 44 + sx * 20; s.put(f'P {p} 4,10 16,5 28,10 28,24 16,30 4,24; p dark 6,11 16,7 26,11 16,15; l black 16,15 16,29 .5; l black 4,10 16,15 28,10 .5; e {p} 16,11 5,2', x, y + 8, 1.05, glow=p, gain=0.1 + 0.3 * g); s.ring(x, y + 2, 7 + 2 * g, p, 0.8, 0.7, 0.4)
    for i in range(6):
        a = (s.t * 1 + i / 6.0) % 1; d = 1 if i % 2 else -1; x = lerp(44 - d * 20, 44 + d * 20, a); yy = y + 2 - math.sin(a * math.pi) * (30 if d > 0 else 20); q = min(1.0, a * 5) * min(1.0, (1 - a) * 5); s.card(x, yy, ('attack', 'skill', 'power')[i // 2], 0.8 * q, d * a * 2 * math.pi, lit=0.4)


@art('mg_mil_anos_de_siesta', 'nebula', 12, 'cyan', 'purple')
def _(s):
    b = s.wave(1) * 0.8; s.shadow(44, 58, 30); s.put('P iron -2,22 34,22 31,30 1,30; r cyan 2,25 8,26; r red 26,25 29,26; P steel -4,19 36,19 36,22 -4,22', 44, 38, 1.35); s.put('E glass 16,18 19,13', 44, 38, 1.35, keep=s.c.y < 42, a=0.42, glow='cyan', gain=0.1)
    s.put(f'P purple 3,19 6,{14 - b:.1f} 18,{13 - b:.1f} 29,17 31,19; E white 5,16 5,3; E skin 6,14 3.4; P purple 4,12 1,3 10,11; l ink 4.6,14.4 6.6,14.4 .5; l gold 3,12 10,12 .6', 44, 38, 1.35); s.put('A white 16,18 17 95,160 .9', 44, 38, 1.35, glow='white', gain=0.4)
    for i in range(3): a = (s.t + i / 3.0) % 1; s.put('R white 10,8 21,10; R white 10,20 21,22; L white 20,11 11,20 1.4', 32 + a * 20 + math.sin(a * 6) * 3, 22 - a * 20, 0.25 + 0.35 * a, a=1 - a, glow='cyan', gain=0.4)
    s.put('E gold 16,16 8; e paper 16,16 6', 76, 14, 0.9); s.put('L dark 16,16 16,11 .9', 76, 14, 0.9, s.t * 4 * math.pi); u = (s.f - 5) / 4.0; 0 <= u <= 1 and s.trail(96, 60, 68, 38, u, 'red', 6, 2.4); s.hit(9, 68, 37, 'cyan', 13, 10, 16)


@art('mg_movimiento_perpetuo', 'arcane_hall', 12, 'pink', 'cyan')
def _(s):
    s.put('L gold 2,-4 30,-4 1; L gold 2,-4 -2,32 1; L gold 30,-4 34,32 1; L gold -3,32 35,32 1.2', 44, 30, 1.35); p = math.sin(s.t * 4 * math.pi)
    for i, kind in enumerate(KINDS):
        a = (-max(0.0, -p) if i == 0 else -max(0.0, p) * -1 if i == 3 else 0.0) * 0.85; x0 = 26 + i * 12; L = 32; x, y = x0 + math.sin(a) * L * (1 if i == 3 else 1), 4 + math.cos(a) * L; s.c.put(s.c.line(x0, 4, x, y), PAL['paper'][2]); s.put('E %s 16,16 11; e white 12,12 3' % INKS[i], x, y, 0.5, glow=INKS[i], gain=0.3); elem_glyph(s.c, s.g, x, y, kind, 0.55, t=s.t)
    for i, h in enumerate((0, 6, 12, 18)): q = (h + 0) % 24; s.hit(q, 32 if i % 2 else 56, 36, 'pink', 14, 12, 16, i); a = (s.f - q) / 6.0; 0 <= a < 1 and (s.mana(44 + (12 if i % 2 else -12) * a, 40 + 12 * a, 1.9), s.card(44 - (16 if i % 2 else -16) * a, 40 + 12 * a, 'skill', 0.55, a * 3))


@art('mg_potencia', 'arcane_chamber', 14, 'cyan', 'pink')
def _(s):
    h = 10; k = s.go(3, h); q = s.hold(h, h + 4, 19, 23)
    for i in range(3): r = 15 * (1 - k); s.f < h and s.mana(36 + math.cos(i * 2.094 + s.t * 8) * r, 34 + math.sin(i * 2.094 + s.t * 8) * r, 2.6)
    for r in range(3):
        for p in range(3): q > 0.03 and s.mana(36 + (p - 1) * 14 * q, 34 + (r - 1) * 16 * q, 2.3 + 0.3 * s.pop(h + 1 + (r + p) % 3, 3))
    s.f >= 21 and [s.mana(36 + math.cos(i * 2.094) * 15, 34 + math.sin(i * 2.094) * 15, 2.6 * s.go(21, 24)) for i in range(3)]
    s.gather(3, 7, 36, 34, 'cyan', 20, 30); s.hit(h, 36, 34, 'cyan', 24, 24, 34, 1, 2); s.put('L yellow 10,8 16,3 22,8 22,13 9,27 24,27 2', 76, 16, 0.75 * (0.75 + 0.25 * k) + 0.2 * s.pop(h, 5), glow='yellow', gain=0.5); s.ring(36, 34, 25 + s.wave(1), 'purple', 0.5, 0.6)


@art('mg_caos_total', room('#0c0718', '#241048', '#3e1a5e', '#120a20'), 13, 'pink', 'yellow')
def _(s):
    h = 11
    for i in range(16): a = i * math.pi / 8 + s.t * 2 * math.pi; r0 = 7 + (i % 2) * 2; s.ray(44 + math.cos(a) * r0, 31 + math.sin(a) * r0, 44 + math.cos(a + 0.5) * 48, 31 + math.sin(a + 0.5) * 40, 1.0, ('purple', 'pink', 'blue', 'orange')[i % 4], 0.35)
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5 + s.t * 2 * math.pi; sp = s.hold(4, 9, 12, 16); r = 21 - 7 * sp; w = math.cos(s.f * 1.5 + i) if 5 <= s.f < 14 else 1.0; new = 9 <= s.f < 22; s.card(44 + math.cos(a) * r * 1.25, 31 + math.sin(a) * r * 0.9, (('power', 'attack', 'skill', 'attack', 'power') if new else ('skill', 'skill', 'attack', 'skill', 'attack'))[i], 0.92, 0.3 * math.sin(a), 1.0, w=w if abs(w) > 0.12 else 0.12, lit=0.2 + 0.7 * s.pop(h, 6))
    s.hit(h, 44, 31, 'pink', 26, 26, 34, 1, 2); [s.sparks(h, 44, 31, p, 8, (1.0, 3.2), 7, i, 0.0) for i, p in enumerate(('yellow', 'cyan', 'lime', 'orange'))]; s.put('X pink 16,16 9 2; X yellow 16,16 6 1.2', 44, 31, 0.7 + 0.2 * s.wave(2), s.t * 4 * math.pi, glow='pink', gain=0.6)


@art('mg_ley_del_ciclo', 'nebula', 14, 'pink', 'gold')
def _(s):
    s.put('O gold 16,16 14 1.2; o yellow 16,16 14 .4', 44, 32, 1.75, glow='gold', gain=0.25)
    for i in range(8): a = s.t * 2 * math.pi / 8 * 2 + i * math.pi / 4; s.put('S yellow 16,16 6 4', 44 + math.cos(a) * 24.5, 32 + math.sin(a) * 24.5, 0.55, a, glow='yellow', gain=0.7)
    u = s.go(3, 13); x = 44 + math.cos(math.pi * (0.5 + u)) * 24 * (1 - s.go(13, 16)); y = 32 + math.sin(math.pi * (0.5 + u)) * 24 * (1 - s.go(13, 16)) if s.f < 21 else 56
    ash = 1 - s.go(4, 13); fade = 1 - s.go(20, 23) if s.f < 23 else 0; s.card(x, y, 'power', 1.0 + 0.45 * s.go(13, 16), 0.0, fade * (0.35 + 0.65 * (1 - ash)) + (0.35 * s.go(21, 24) if s.f >= 21 else 0), lit=0.7 * (1 - ash))
    if ash > 0.1 and s.f < 21: s.put('P grey 9,5 23,5 24,14 21,27 11,27 8,18; l black 11,9 20,16 .5; l fire 12,25 20,24 .7', x, y, 0.75, a=ash * 0.8); s.sparks(s.f - s.f % 3, x, y, 'pink', 6, (0.4, 1.2), 4, s.f, -0.06)
    s.hit(15, 44, 32, 'pink', 20, 20, 28, 1); s.glow(44, 32, 26, 'pink', 0.2 + 0.5 * s.hold(12, 15, 19, 23))
