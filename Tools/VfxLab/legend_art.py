"""Animated pixel-art illustrations for the third lot of cards (Domain LegendContent; 88x64, 24 frames at 12 fps, seamless loop), first part: the neutral ones.
The words of the drawings and what every scene shares are in legend_kit.py. The cards that wink at a series do it with their name and what they do: everything here is drawn for the game."""
import math

from legend_kit import Gallery, room, lerp, ease_out

art = Gallery(); CARDS, render = art.CARDS, art.render

BALL = 'E white 16,16 9; l blue 8,13 24,19 1; l yellow 18,8 14,24 1; l grey 9,20 15,16 22,9 .4; e white 12,11 2.4'
FIST = 'P skin 5,11 20,9 25,13 25,21 20,25 5,23; l choc 14,10 14,14 .4; l choc 18,10 19,14 .4; L skin 9,13 16,17 1.6; r red 3,11 8,24; l wine 5,12 5,23 .4'
PALM = 'P skin 8,28 7,18 10,15 10,5 13,5 13,14 15,14 15,3 18,3 18,14 20,14 20,5 23,5 23,20 20,28; L skin 8,20 4,15 1.4; r white 8,26 20,30'
KING = 'P bone 11,30 21,30 20,26 18,12 14,12 12,26; E bone 16,11 5,3; r bone 9,28 23,31; L bone 16,8 16,2 1; L bone 13.4,4.6 18.6,4.6 1'
QUEEN = 'P dark 10,30 22,30 20,25 18,13 14,13 12,25; P dark 9,12 7,4 12,8 16,2 20,8 25,4 23,12; r dark 8,28 24,31; e red 16,10 1.6; e pink 16,2.4 1.4'
HELM = 'P steel 7,24 6,12 11,5 21,5 26,12 25,24 19,28 13,28; r ink 10,14 22,16; r ink 15,14 17,24; P red 14,6 16,-3 24,-2 20,6; l white 10,9 9,20 .6'
COUCH = 'P orange 5,8 27,8 28,20 4,20; R orange 1,14 6,26; R orange 26,14 31,26; R orange 6,19 26,25; l red 16,9 16,24 .5; l choc 5,28 5,30 1; l choc 27,28 27,30 1'
SPEAKER = 'P red 6,12 12,12 26,3 26,29 12,20 6,20; E gold 26,16 2.4,13; e dark 26,16 1.2,9; R steel 3,13 6,19; P steel 9,20 14,20 13,29 9,29; l white 10,13 23,6 .5'
CROWN = 'P gold 4,24 3,9 10,15 16,5 22,15 29,9 28,24; R gold 4,24 28,28; e red 10,26 1.4; e blue 16,26 1.4; e red 22,26 1.4; e yellow 16,6 1.6'


@art('a_tirachinas', 'timber_alley', 12, 'gold', 'orange')
def _(s):
    s.foe(70, 28, 11, 14, 17); pull = s.hold(1, 7, 8, 9) + s.pop(10, 2) * 0.4 + s.pop(13, 2) * 0.4; x, y = 24, 34; b = (x - 4 - 11 * pull, y - 9 + 3 * pull)
    s.put('L wood 16,31 16,18 2; L wood 16,18 8,7 1.9; L wood 16,18 24,7 1.9; r red 13,23 19,26', x, y, 1.15)
    for sx in (-9, 9):
        s.c.put(s.c.line(x + sx, y - 10, *b), (0.78, 0.2, 0.18, 1)); s.c.put(s.c.line(x + sx, y - 9, b[0], b[1] + 1), (0.5, 0.1, 0.12, 1))
    if s.f < 9: s.put('E stone 16,16 5; e grey 14,14 2', *b, 0.6)
    for h in (11, 14, 17):
        u = (s.f - h + 3) / 3.0
        if 0 <= u < 1: s.trail(x, y - 10, 70, 28, u, 'steel', 5, 2.2); s.put('E stone 16,16 5; e grey 14,14 2', lerp(x, 70, u), lerp(y - 10, 28, u), 0.6, u * 6)
        s.hit(h, 70, 28, 'gold', 12, 10, 14, h, 1)


@art('m_rosquilla', 'tavern', 6, 'pink', 'gold')
def _(s):
    y = 27 + s.wave(1) * 1.2; bites = (s.f >= 9) + (s.f >= 15); back = s.go(20, 23); s.shadow(44, 50, 18); keep = (s.c.x >= 0)
    for i in range(int(bites)):
        for q in ((63, 14), (66, 21), (58, 9)) if i == 0 else ((64, 32), (68, 26), (59, 38)): keep &= ~s.c.disc(q[0] - 2, q[1] + 3, 7)
    text = 'O straw 16,17 8 5; O pink 16,16 8 4.2; l white 9,9 11,10 .5; l yellow 20,8 22,9 .5; l cyan 24,17 24,19 .5; l white 8,18 9,20 .5; l lime 14,24 16,24 .5; l yellow 10,14 9,13 .5; l cyan 20,23 22,22 .5; l lime 15,7 16,8 .5'
    s.put(text, 44, y, 1.45, keep=keep, glow='pink', gain=0.12)
    if back > 0: s.put(text, 44, y, 1.45, a=back)
    for h in (9, 15): s.sparks(h, 62, 20 if h == 9 else 34, 'pink', 16, (0.6, 2.0), 7, h, 0.16)
    for i in range(3): a = (s.f - 16 - i * 2) / 6.0; s.put('R green 14,8 17,23; R green 8,14 23,17', 16 + i * 9, 40 - a * 16, 0.32, a=1 - abs(a - 0.4) * 1.6 if 0 <= a <= 1 else 0, glow='green')
    s.mana(76, 40 - 3 * s.go(17, 20), 2.6 * s.hold(16, 18, 21, 23)); s.hit(17, 76, 38, 'cyan', 9, 8, 10)


@art('a_saque_flotante', 'arena', 13, 'gold', 'blue')
def _(s):
    s.put('L wood 16,2 16,34 1; r white 15,3 17,16', 44, 34, 1.2); s.c.put((abs(s.c.x - 44) < 2) & (s.c.y > 20) & (s.c.y < 36) & ((s.c.y % 4) < 1), (0.4, 0.4, 0.6, 1)); s.foe(74, 32, 14, r=7)
    u = s.f / 14.0
    if u <= 1: x, y = lerp(8, 74, u), 34 - math.sin(u * math.pi) * 22 + math.sin(u * 21) * 2.4; s.trail(8, 34, 74, 34, u, 'ice', 5, 2.4, 22); s.put(BALL, x, y, 0.72, u * 2)
    else: a = (s.f - 14) / 10.0; s.put(BALL, 74 + a * 16, 32 - math.sin(a * math.pi) * 14, 0.72, 2 + a * 3, a=1 - a)
    s.hit(14, 74, 32, 'gold', 16, 16, 20, 1, 2)
    for i in range(3): s.put('P orange 8,10 24,10 16,24', 60 + i * 11, 10 + 3 * s.go(15, 18), 0.4 * s.hold(15, 17, 21, 23), glow='orange')
    s.put(PALM, 8 - 5 * s.go(1, 6), 40, 0.8, -0.3 + 0.9 * s.pop(0, 4))


@art('e_recepcion', 'arena', 10, 'cyan', 'blue')
def _(s):
    h = 9; u = s.f / float(h)
    for sx in (-1, 1): s.put('P skin 14,2 19,2 21,22 12,24; r white 12,16 21,22', 44 + sx * 5, 47 + 2 * s.pop(h, 4), 0.95, sx * 0.62)
    if s.f <= h: x, y = lerp(92, 44, u), lerp(-6, 32, u * u)
    else: a = (s.f - h) / 15.0; x, y = 44 + a * 6, 32 - math.sin(min(1, a * 1.2) * math.pi * 0.62) * 46
    if s.f <= h: s.trail(92, -6, 44, 32, u, 'fire', 6, 3)
    s.put(BALL, x, y, 0.8, -s.f * 0.4); s.hit(h, 44, 33, 'cyan', 14, 12, 16, 2, 1); s.ward(44, 36, 16 + 5 * s.go(h, h + 5), 1 - s.go(h + 4, h + 10) if s.f >= h else 0)
    s.card(74, 40 - 6 * s.go(13, 17), 'skill', 0.95 * s.hold(12, 15, 20, 23), 0.15)


@art('a_remate_rapido', 'arena_night', 11, 'fire', 'gold')
def _(s):
    h = 10; s.foe(72, 44, 13, r=8); up = s.go(0, 7, ease_out); bx, by = 38, 40 - 27 * up
    if s.f < h: s.put(BALL, bx, by, 0.75, s.f * 0.5)
    else:
        u = min(1.0, (s.f - h) / 3.0)
        if u < 1: s.ray(bx, 13, lerp(bx, 72, u), lerp(13, 44, u), 4, 'fire'); s.put(BALL, lerp(bx, 72, u), lerp(13, 44, u), 0.75, s.f)
    k = s.go(6, h); s.put(PALM, 22 + 10 * k, 30 - 18 * k + 12 * s.go(h, 16), 0.85, -0.9 + 1.7 * s.go(8, h + 1) - 0.8 * s.go(17, 23), a=1); s.hit(h, 38, 13, 'gold', 14, 8, 12)
    s.hit(13, 72, 44, 'fire', 20, 22, 24, 3, 2); s.num('x2', 66, 12, 14, 21, 2)


@art('m_colocacion', room('#0a1024', '#16204a', '#24305e', '#101830'), 13, 'gold', 'cyan')
def _(s):
    lift = s.hold(3, 9, 18, 23); s.glow(44, 14, 26, 'gold', 0.5 * lift)
    for sx in (-1, 1): s.put(PALM, 44 + sx * 14, 48 - 7 * lift, 0.95, sx * (0.38 - 0.2 * lift), w=-sx)
    y = 34 - 17 * lift; two = s.hold(10, 13, 18, 21)
    if two > 0.05: s.card(44 + 15 * two, y, 'attack', 1.2, 0.16 * two, 0.75, lit=0.6)
    s.card(44 - 15 * two, y, 'attack', 1.2, -0.16 * two, lit=0.2 + 0.4 * lift); s.gather(3, 7, 44, 18, 'gold', 16, 26); s.hit(10, 44, 17, 'gold', 14, 14, 20)


@art('e_libero', 'arena', 12, 'cyan', 'orange')
def _(s):
    h = 10; k = s.go(3, h, ease_out); x = 14 + 28 * k - 28 * s.go(18, 23); s.shadow(x, 54, 14); s.put('P orange 6,4 26,4 26,18 16,30 6,18; r white 13,9 19,11; r white 17,11 19,22; l yellow 7,5 7,17 .6', x, 42, 1.05, 0.5 * s.hold(3, h, 17, 22))
    if 3 <= s.f < h + 2: s.smoke(4, x - 14, 52, 5, 7, 0.8, 4, 1)
    u = s.f / float(h)
    if s.f <= h: s.trail(92, 2, 48, 40, u, 'fire', 6, 2.6); s.put(BALL, lerp(92, 48, u), lerp(2, 40, u), 0.6, s.f)
    else: a = (s.f - h) / 14.0; s.put(BALL, 48 + a * 30, 40 - math.sin(a * math.pi * 0.7) * 46, 0.6, -s.f * 0.4)
    s.hit(h, 48, 39, 'cyan', 12, 14, 18, 4, 1); s.ward(44, 40, 20, s.hold(h, h + 1, h + 3, h + 9)); s.card(70, 38 - 7 * s.go(13, 16), 'skill', 0.9 * s.hold(12, 15, 20, 23), 0.2)


@art('a_gira_gira', 'ballroom', 9, 'pink', 'purple')
def _(s):
    for i, x in enumerate((14, 74, 44)): s.foe(x, (40, 40, 12)[i], *((6, 14), (9, 17), (12, 20))[i], r=6.5)
    w = abs(math.cos(s.t * 6 * math.pi)); s.shadow(44, 54, 12)
    s.put('P pink 16,2 24,14 30,28 2,28 8,14; l purple 16,4 9,27 .7; l purple 16,4 23,27 .7; P gold 10,8 22,8 22,11 10,11; E skin 16,3 4', 44, 36, 1.0, 0.1 * s.wave(3), w=0.55 + 0.45 * w)
    for r, n, ph in ((22, 3, 0.0), (28, 2, 0.4)):
        for i in range(n): a = s.t * 6 * math.pi + i * 2 * math.pi / n + ph; s.slash(s.f, 44 + math.cos(a) * r, 36 + math.sin(a) * r * 0.55, a + math.pi / 2, 9, 2.4, 'pink')
    s.ring(44, 40, 20 + 2 * s.wave(3), 'purple', 0.6, 0.6, 0.5)
    for i, x in enumerate((14, 74, 44)):
        for h in ((6, 14), (9, 17), (12, 20))[i]: s.hit(h, x, (40, 40, 12)[i], 'pink', 10, 8, 11, i)


@art('a_enviar_la_carta', 'dojo', 11, 'gold', 'red')
def _(s):
    s.foe(76, 20, 14, r=7); h = 9
    for i in range(5):
        x = 14 + i * 12
        if i == 3 and s.f >= h: continue
        s.put('P paper 9,4 23,4 23,28 9,28; l choc 19,8 19,18 .7; l choc 15,8 15,22 .7; l choc 12,8 12,14 .7', x, 48, 0.62, 0.0)
    k = s.go(4, h + 1); s.put(PALM, 26 + 30 * k - 30 * s.go(17, 23), 44 - 7 * math.sin(k * math.pi), 0.95, 1.2 + 0.5 * k); s.slash(h, 48, 45, -0.35, 26, 3.4, 'gold', 5)
    if s.f >= h: u = min(1.0, (s.f - h) / 5.0); s.trail(50, 46, 76, 20, u, 'gold', 6, 2, 6); s.put('P paper 9,4 23,4 23,28 9,28; e red 16,16 4', lerp(50, 76, u), lerp(46, 20, u) - math.sin(u * math.pi) * 6, 0.62 * (1 - s.go(14, 17)), u * 9)
    s.hit(14, 76, 20, 'gold', 16, 16, 18, 5, 1)


@art('m_memorizar', 'dojo', 15, 'cyan', 'gold')
def _(s):
    s.put('E white 16,16 13,8; e purple 16,16 6.4; e ink 16,16 3; e white 13,13 1.8; L choc 4,9 16,5 28,9 1.2', 44, 14, 0.95, w=1.0, glow='purple', gain=0.15)
    for i in range(3):
        born = 4 + i * 4; k = s.hold(born, born + 3, 20, 23); x = 20 + i * 24
        if 0 < s.f - born + 3 < 6: s.ray(44, 18, x, 38, 1.4, 'cyan', 0.7 * (1 - abs(s.f - born) / 4.0))
        w = abs(math.cos(k * math.pi)); s.put('P paper 8,3 24,3 24,29 8,29; l choc 20,8 20,20 .8; l choc 16,8 16,24 .8; l choc 12,8 12,16 .8' if k > 0.5 else 'P green 8,3 24,3 24,29 8,29; l lime 10,5 22,5 22,27 10,27 10,5 .6', x, 44, 0.9, w=max(0.12, w), glow='cyan' if k > 0.5 else None, gain=0.25)
        s.hit(born + 2, x, 42, 'cyan', 8, 7, 11, i)


@art('m_haiku', 'bamboo_grove', 17, 'pink', 'green')
def _(s):
    s.put('R paper 5,2 27,30; E wood 16,1 13,1.8; E wood 16,31 13,1.8', 44, 31, 1.55)
    for i, (n, x) in enumerate(((5, 57), (7, 44), (5, 31))):
        for j in range(n):
            on = s.f >= 2 + i * 5 + j * 0.7 and s.f < 23
            if on: y = 14 + j * 5.0; s.put(('l ink 12,13 20,13 1; l ink 16,10 14,21 1', 'l ink 12,12 20,20 1; l ink 19,11 12,19 1', 'l ink 12,16 20,16 1; l ink 16,11 16,21 1', 'l ink 12,20 16,12 20,20 1')[(i * 3 + j) % 4], x, y, 0.42)
    s.put('L wood 26,2 14,18 1; P ink 14,17 16,20 9,27 10,20', *((lerp(70, 62, s.go(0, 3)), 12 + (s.f % 5) * 4) if s.f < 6 else (lerp(52, 50, 0), 10 + (s.f - 6) % 6 * 5) if s.f < 12 else (38, 10 + (s.f - 12) % 5 * 5) if s.f < 17 else (72, 20)), 0.7)
    for i in range(6): a = (s.t + i / 6.0) % 1; s.put('E pink 16,16 5,3', 8 + i * 14 + math.sin(a * 9 + i) * 5, a * 66 - 2, 0.42, a * 7 + i)
    s.ward(14, 34, 9, s.hold(16, 18, 21, 23)); s.hit(18, 74, 30, 'fire', 11, 10, 13); s.put('H green 16,16 1', 14, 34, 0.5 * s.hold(16, 18, 21, 23))


@art('a_muerte_subita', 'dojo', 12, 'fire', 'red')
def _(s):
    h = 11; s.glow(44, 34, 30, 'red', 0.25 + 0.3 * s.go(2, h)); k = s.hold(0, 8, 16, 22); s.card(24 - 40 * s.go(h, h + 3) * (1 - s.go(20, 23)), 34, 'skill', 1.25, -0.08, 1 - s.go(h, h + 3) * (1 - s.go(20, 23)))
    s.card(64, 34 - 2 * k, 'attack', 1.35 + 0.15 * k, 0.05, lit=0.3 + 0.5 * k); s.slash(h, 26, 32, -0.75, 34, 4.6, 'fire', 6); s.hit(h, 26, 32, 'fire', 18, 20, 22, 6, 2); s.gather(3, 8, 64, 33, 'red', 16, 24)
    s.num('1', 24, 9, 1, h, 2, 'white'); s.num('1', 64, 9, 1, 22, 2, 'fire'); s.num('0', 24, 9, h, 21, 2, 'red')


@art('a_tres_sables', 'moor', 12, 'steel', 'teal')
def _(s):
    s.foe(62, 30, 7, 11, 16, r=10); B = 'P steel 14,-6 17,-8 19,16 14,16; l white 15,-4 15.6,14 .4; E gold 16,17 5,1.6; L %s 16,19 16,29 1.4'
    for i, (hit, pal, a0, x, y) in enumerate(((7, 'white', -0.7, 14, 42), (11, 'green', 0.1, 24, 46), (16, 'wine', 0.8, 34, 48))):
        k = s.go(hit - 4, hit, ease_out) * (1 - s.go(hit + 2, hit + 6)); s.put(B % pal, x + 26 * k, y - 12 * k, 0.95, a0 * 0.4 + 1.25 * k)
        s.slash(hit, 62, 30, (-0.8, 0.5, -0.05)[i], (20, 22, 34)[i], (3, 3.4, 6)[i], ('steel', 'green', 'fire')[i], 5); s.hit(hit, 62, 30, ('steel', 'green', 'fire')[i], (12, 14, 22)[i], 10 + 5 * i, 14 + 5 * i, i, 1 + (i == 2))


@art('a_se_busca', 'lantern_alley', 11, 'gold', 'orange')
def _(s):
    j = s.pop(8, 4); s.put('P paper 6,1 26,2 25,30 23,29 7,31; r choc 9,4 23,6; R brass 9,9 23,21; r choc 10,24 22,25; r red 12,27 20,28', 34 + j, 31, 1.6); s.foe(34 + j, 30, 8, r=7)
    u = s.go(4, 8, lambda t: t); s.put('P steel 26,3 29,6 17,20 13,16; P gold 9,15 17,23 15,25 7,17; L wine 11,21 5,27 1.4', lerp(86, 45, u), lerp(2, 20, u), 0.95, math.pi * 0.0 + math.pi, a=1 - s.go(20, 23)) if s.f >= 3 else None
    s.hit(8, 37, 28, 'gold', 14, 12, 16, 7, 1)
    for i in range(7):
        a = (s.f - 10 - i) / 7.0
        if 0 <= a <= 1: s.put('E gold 16,16 8; e yellow 16,16 5; l orange 16,12 16,20 1', 60 + (i * 7) % 24, -4 + a * a * 58, 0.36, w=abs(math.cos(a * 9 + i)))
    for i in range(5): s.put('E gold 16,16 9,4; e yellow 15,15 6,1.6', 62 + i * 5, 54 - (i % 2) * 3, 0.5 * s.hold(13 + i, 15 + i, 21, 23))


@art('m_en_un_descanso', 'attic_room', 14, 'cyan', 'orange')
def _(s):
    s.shadow(44, 56, 34); s.put(COUCH, 44, 38, 1.75); s.put('P green 8,0 16,-8 24,0; r gold 15,1 17,20', 80, 34, 0.9, glow='yellow', gain=0.15); two = s.hold(9, 13, 20, 23)
    for i in range(3):
        x = 28 + i * 16; y = 33 + math.sin(s.t * 2 * math.pi + i) * 0.8
        for sg in (-1, 1): s.mana(x + sg * 4.4 * two, y - 2 * two, 2.2)
        s.hit(10, x, y, 'cyan', 8, 6, 11, i)
    for i in range(3): a = (s.t * 1 + i / 3.0) % 1; s.put('R white 10,8 21,10; R white 10,20 21,22; L white 20,11 11,20 1.4', 66 + a * 10, 22 - a * 18, 0.22 + 0.2 * a, a=1 - a)


@art('m_buenas_noticias', 'attic_room', 12, 'gold', 'red')
def _(s):
    k = 1 + 0.08 * s.pop(6, 4) + 0.08 * s.pop(12, 4); s.put(SPEAKER, 20, 34, 1.25 * k, -0.18 + 0.04 * s.wave(4))
    for i in range(3): a = (s.t * 2 + i / 3.0) % 1; s.put('A yellow 16,16 9 -40,40 1.2', 32 + a * 20, 27 - a * 4, 0.6 + a, -0.2, a=(1 - a) * 0.9, glow='yellow')
    for i, (h, kind) in enumerate(((6, 'attack'), (12, 'power'))):
        u = s.go(h, h + 5, ease_out); s.card(lerp(36, 60 + i * 15, u), lerp(28, 22 + i * 7, u) - math.sin(u * math.pi) * 6, kind, 1.15 * u * (1 - s.go(20, 23)), -0.15 + 0.3 * i, lit=0.4); s.hit(h, 40, 26, 'gold', 11, 10, 14, i)
    s.card(70, 50 + 14 * (1 - s.hold(15, 18, 21, 23)), 'attack', 0.8, 1.3, 1, frame=None); s.put('E red 16,16 7,3', 70, 51 + 14 * (1 - s.hold(15, 18, 21, 23)), 0.7)


@art('m_vender_un_monorrail', 'crossroads', 13, 'gold', 'blue')
def _(s):
    s.c.put((s.c.y >= 29) & (s.c.y < 32), (0.5, 0.52, 0.66, 1)); s.c.put((s.c.y >= 29) & (s.c.y < 30), (0.85, 0.88, 1, 1))
    for x in (10, 44, 78): s.put('P stone 13,0 19,0 21,30 11,30; r grey 10,0 22,2', x, 45, 0.85)
    x = -30 + (s.f % 24) * 6.2; s.put('P red 0,10 24,10 32,20 32,25 0,25; r gold 0,21 32,22; r glass 3,13 8,18; r glass 11,13 16,18; r glass 19,13 24,18; e yellow 30,22 1.6', x, 19, 1.35); s.put('R red 0,10 32,25; r gold 0,21 32,22; r glass 4,13 9,18; r glass 13,13 18,18; r glass 22,13 27,18', x - 45, 19, 1.35)
    for i, h in enumerate((8, 11, 14)):
        fx = 20 + i * 24; s.foe(fx, 52, h, r=5.5)
        for j in range(3):
            a = (s.f - h - j) / 6.0
            if 0 <= a <= 1: s.put('E gold 16,16 8; e yellow 16,16 5', fx - 5 + j * 5, 46 - math.sin(a * math.pi) * 20, 0.36, w=abs(math.cos(a * 8)), glow='gold')
        s.put('P purple 9,8 23,8 16,22', fx, 42, 0.3 * s.hold(h, h + 2, 21, 23), glow='purple')


@art('m_ojo_que_copia', 'mirror_hall', 13, 'orange', 'purple')
def _(s):
    o = 0.25 + 0.75 * s.hold(2, 7, 18, 22); s.put(f'E white 16,16 14,{9 * o:.2f}', 44, 17, 1.2, glow='orange', gain=0.2)
    s.put('e orange 16,16 6.6; e yellow 16,16 4.6; P paper 13.6,12 18.4,12 18.4,20 13.6,20; p red 16,13.6 17.6,16 16,18.4 14.4,16; e white 12.6,12.6 1.2', 44, 17, 1.2, keep=((s.c.x - 44) / 16.8) ** 2 + ((s.c.y - 17) / (10.8 * o)) ** 2 < 0.92)
    s.put('L choc 1,16 8,8 16,5 24,8 31,16 1', 44, 17 + 6 * (1 - o), 1.2); two = s.hold(9, 13, 19, 23); s.card(44 - 17 * two, 45, 'attack', 1.1, lit=0.3)
    if two > 0.04: s.card(44 + 17 * two, 45, 'attack', 1.1, a=0.85, false=1.0, lit=0.4)
    if 8 <= s.f < 13: s.ray(44, 22, 44, 42, 5 - (s.f - 8), 'orange', 0.75)
    s.hit(9, 44, 44, 'orange', 13, 14, 18)


@art('m_reunir_energia', 'canyon', 15, 'cyan', 'gold')
def _(s):
    k = s.go(1, 18); r = 3 + 11 * k * (1 - s.go(20, 23)); y = 27; s.glow(44, y, 20 + 24 * k, 'cyan', 0.7)
    for i in range(3): s.gather(i * 6, 6, 44, y, 'cyan', 18, 30, i)
    for sx in (-1, 1): s.put(PALM, 44 + sx * (13 + r * 0.8), 40, 0.9, sx * 0.55, w=-sx)
    s.c.put(s.c.disc(44, y, r + 1.2), (0.07, 0.4, 0.62, 1)); s.c.put(s.c.disc(44, y, r), (0.28, 0.82, 0.95, 1)); s.c.put(s.c.disc(43, y - 1, r * 0.66), (0.72, 0.97, 1, 1)); s.c.put(s.c.disc(42.5, y - 1.5, r * 0.36), (1, 1, 1, 1)); s.g.add(s.c.disc(44, y, r), (0.3, 0.8, 1, 1), 0.7)
    for i in range(4): a = s.t * 4 * math.pi + i * math.pi / 2; s.star(44 + math.cos(a) * (r + 5), y + math.sin(a) * (r + 3) * 0.6, 3, 'cyan')
    s.multi(3, 74, 12, 17) if 17 <= s.f < 23 else None; s.hit(17, 44, y, 'cyan', 18, 16, 26, 8)


@art('m_una_sola_silaba', 'dojo', 13, 'gold', 'cyan')
def _(s):
    s.put('P brass 10,8 22,8 25,24 7,24; E brass 16,8 6,3; r gold 7,23 25,26; E gold 16,28 2.4; l paper 11,11 9,22 .7; O brass 16,3 2 .8', 16, 22, 1.05, 0.3 * s.pop(3, 6) * math.sin(s.f * 1.6)); s.hit(3, 18, 28, 'gold', 9, 8, 13)
    for i in range(3):
        a = (s.f - 3 - i * 2) / 10.0
        if 0 <= a <= 1: s.put('A cyan 16,16 10 -50,50 .9', 20 + a * 40, 28, 0.6 + a * 1.6, a=1 - a, glow='cyan')
    for i in range(4):
        h = 6 + i * 3; u = s.go(h, h + 4, ease_out) * (1 - s.go(21, 23)); x = 38 + i * 13; s.card(x, 50 - 18 * u, ('skill', 'attack', 'skill', 'power')[i], 0.85 + 0.15 * u, (0.5 - u * 0.5) * 0.6, lit=0.6 * u + (0.5 if i == 3 and u > 0.9 else 0)); s.hit(h, x, 47, 'cyan', 7, 6, 9, i)
    s.hit(18, 77, 32, 'gold', 13, 12, 16)


@art('m_cien_poemas', 'dojo', 16, 'pink', 'gold')
def _(s):
    n = int(1 + 9 * s.hold(1, 14, 20, 23))
    for col, x in enumerate((24, 44, 64)):
        for i in range(max(1, min(9, n - col + 1))): s.put('P paper 4,12 28,12 29,17 3,17; l choc 7,14 20,14 .5; r red 24,13 26,15' if i % 2 else 'P white 4,12 28,12 29,17 3,17; l choc 9,14 24,14 .5', x + (i * 7 + col * 5) % 3 - 1, 53 - i * 4.2, 0.72)
    for i in range(7): a = (s.t + i / 7.0) % 1; s.put('E pink 16,16 5,3; e white 14,15 1.4', (i * 13 + 6 + a * 18) % 92, a * 68 - 3, 0.5, a * 6 + i, glow='pink', gain=0.3)
    s.hit(14, 44, 18, 'gold', 15, 14, 20)
    if 14 <= s.f < 22: s.multi(int(1 + (s.f - 14) / 2), 44, 9, 14 + (s.f - 14) // 2 * 2)


@art('a_grano_en_el_tablero', 'war_table', 17, 'gold', 'yellow')
def _(s):
    n = [1, 1, 2, 2, 4, 4, 8, 8, 16, 16, 32, 32, 64, 64, 64, 64, 64, 64, 64, 64, 64, 16, 4, 1][s.f]; k = 6.4
    for r in range(6):
        for q in range(8):
            y0 = 16 + r * k * 0.98; w = 1 + (y0 - 16) / 70.0; x0 = 44 + (q - 4) * k * 1.25 * w; m = s.c.poly([(x0, y0), (x0 + k * 1.25 * w, y0), (x0 + k * 1.25 * (w + 0.09), y0 + k), (x0 - 0.2 * w, y0 + k)]); s.c.put(m, (0.86, 0.78, 0.6, 1) if (r + q) % 2 else (0.28, 0.17, 0.14, 1))
    for i in range(min(64, n)):
        q = (i * 29) % 48; r, p = q // 8, q % 8; w = 1 + (r * k) / 70.0; x, y = 44 + (p - 3.5) * k * 1.25 * w + (i * 5) % 5 - 2, 19 + r * k * 0.98 + (i * 3) % 3 - (2 if n >= 64 and i % 3 == 0 else 0); s.put('E straw 16,16 7,10; e yellow 14,13 3,5', x, y, 0.2, 0.6 + i, glow='yellow', gain=0.25)
    s.put('P straw 3,28 9,12 16,2 23,12 29,28; p yellow 10,14 16,5 17,20 8,26', 44, 32, 1.5 * s.hold(12, 16, 20, 23), glow='gold', gain=0.3); s.hit(13, 44, 30, 'gold', 20, 24, 30, 1, 1)
    for i in range(6): s.num(str(2 ** i), 78, 10, 1 + i * 2, 3 + i * 2, 2)
    s.num('64', 76, 10, 13, 21, 2)


@art('a_perder_la_cabeza', 'arena_night', 12, 'fire', 'red')
def _(s):
    h = 13; s.foe(72, 26, h, r=9); s.shadow(20, 55, 14); k = s.go(4, 7); s.put('R choc 4,14 28,30; r gold 4,20 28,21; r gold 15,14 17,30; r red 7,16 13,18; r red 19,23 25,27', 20, 44, 0.95); lid = s.hold(4, 6, 20, 23); s.put('P choc 4,14 28,14 28,10 4,10; r gold 4,12 28,13', 20 - 9 * lid, 44 - 6 * lid, 0.95, -1.5 * lid)
    top = 34 - 12 * s.hold(5, 7, 10, 20) + 2 * s.wave(6)
    if lid > 0.1: [s.put('E steel 16,16 8,2.6; e dark 16,16 5,1', 20 + (i % 2) - 0.5, lerp(42, top, i / 5.0), 0.85) for i in range(6)]
    u = (s.f - 7) / 6.0
    if s.f < 7: s.put(HELM, 20, lerp(52, 28, k), 0.6, keep=s.c.y < 42) if k > 0 else None
    elif u <= 1: s.trail(20, 24, 72, 26, u, 'fire', 7, 3.2, 14); s.put(HELM, lerp(20, 72, u), lerp(24, 26, u) - math.sin(u * math.pi) * 14, 0.8, u * 7)
    else: a = (s.f - 13) / 9.0; s.put(HELM, 72 - a * 22, 26 + a * a * 40 - 12 * a, 0.75, 7 + a * 5, a=1 - s.go(18, 21))
    s.hit(h, 72, 26, 'fire', 22, 26, 26, 2, 3); s.num('x4', 70, 52, 14, 21, 2)


@art('a_segunda_marcha', room('#1a0a10', '#3a1016', '#5a1a18', '#1c0c10'), 13, 'fire', 'red')
def _(s):
    G = 'E {0} 16,16 9; ' + '; '.join(f'L {{0}} {16 + math.cos(i * math.pi / 4) * 9:.1f},{16 + math.sin(i * math.pi / 4) * 9:.1f} {16 + math.cos(i * math.pi / 4) * 13:.1f},{16 + math.sin(i * math.pi / 4) * 13:.1f} 1.9' for i in range(8)) + '; e dark 16,16 4; o iron 16,16 6.6 .6'
    fast = 1 + 2 * s.hold(6, 8, 18, 23); a = s.t * 2 * math.pi / 8 * 8 * 1; b = 2 * math.pi * s.t * 2
    s.put(G.format('steel'), 28, 34, 1.25, b, glow='fire', gain=0.25 * s.hold(6, 9, 18, 23)); s.put(G.format('gold'), 60, 27, 0.95, -b - 0.4, glow='fire', gain=0.3 * s.hold(6, 9, 18, 23)); s.put(G.format('red'), 64, 51, 0.6, b * 1 + 0.2)
    for i in range(3): s.smoke(6 + i * 4, 14 + i * 26, 14, 4, 8, 1.0, 5, i, 'white')
    s.put('H red 16,16 1', 28, 34, 0.5 + 0.16 * s.pop(6, 3) + 0.16 * s.pop(9, 3) + 0.16 * s.pop(12, 3) + 0.16 * s.pop(15, 3), glow='red'); s.hit(6, 44, 31, 'fire', 16, 16, 24, 3, 1)
    for h in (9, 12, 15): s.sparks(h, 45, 31, 'fire', 12, (1.0, 3.0), 5, h, 0.12)
    s.put('P red 14,8 16,-4 18,8; T fire 16,14 4', 6, 40 - 4 * s.wave(3), 0.6); s.num('x2', 76, 10, 8, 21, 2, 'fire')


@art('m_orden_absoluta', 'throne_room', 13, 'red', 'purple')
def _(s):
    h = 11; s.foe(24, 44, h + 6, r=8); s.foe(66, 44, r=8); s.put('E white 16,16 13,8.4; e red 16,16 6.6; p ink 16,10 18.6,16 16,22 13.4,16; l ink 10,16 22,16 .7; l wine 16,3 16,6 1; l wine 6,6 8,8 1; l wine 26,6 24,8 1', 44, 14, 1.0 + 0.12 * s.pop(6, 4), glow='red', gain=0.3)
    if 6 <= s.f < 11: s.ray(44, 16, 66, 42, 3.4 - abs(s.f - 8), 'red', 0.85)
    s.put(CROWN, 66, 31 - 8 * (1 - s.go(8, h)), 0.5 * s.hold(8, h, 21, 23), glow='gold'); s.put('l white 8,0 10,16 .5; l white 16,0 16,14 .5; l white 24,0 22,16 .5', 66, 14, 1.1 * s.hold(9, 11, 20, 22))
    k = s.go(13, 17) * (1 - s.go(19, 22)); s.put(FIST, 58 - 24 * k, 44, 0.75 * s.hold(12, 14, 20, 22), w=-1); s.hit(17, 28, 44, 'red', 18, 18, 20, 4, 2); s.hit(h, 66, 40, 'red', 12, 10, 14)


@art('m_contrato_de_estrellas', 'nebula', 14, 'yellow', 'pink')
def _(s):
    s.put('P paper 5,2 27,2 27,28 5,28; E paper 16,2 12,1.8; E paper 16,29 12,2; l choc 9,7 23,7 .5; l choc 9,10 23,10 .5; l choc 9,13 18,13 .5', 28, 33, 1.35, -0.08); k = s.go(3, 9) * (1 - s.go(21, 23))
    for i in range(int(12 * k)): s.put('e purple 16,16 5', 17 + i * 1.7, 45 + math.sin(i * 1.3) * 2.6 - i * 0.2, 0.32, glow='pink')
    s.put('P white 28,0 31,3 16,20 12,22 13,17; l grey 28,2 14,19 .4; p dark 12,22 13,18 15,20', 18 + 21 * k + 7, 38 + 1.5 * math.sin(s.f * 2.1), 0.8)
    up = s.go(9, 13); y = 26 + 2 * s.wave(1); s.glow(66, y, 24, 'yellow', 0.6 * up * (1 - s.go(21, 23))); s.put('E gold 16,16 11; E navy 16,16 8.4; e purple 13,13 3; e white 11.6,11.6 1.2; l gold 5,16 1,10 .8; l gold 27,16 31,10 .8; l gold 1,10 31,10 .4', 66, y, 1.0 + 0.1 * s.pop(10, 4), glow='pink', gain=0.2 + 0.4 * up); s.put('S yellow 16,17 5', 66, y, 1.0 * s.hold(9, 11, 21, 23), glow='yellow')
    s.hit(10, 66, y, 'yellow', 20, 18, 24, 2)
    for i in range(5): a = s.t * 2 * math.pi + i * 1.257; s.star(66 + math.cos(a) * 17, y + math.sin(a) * 9, 3, ('yellow', 'pink')[i % 2])


@art('m_voluntad_del_rey', 'ruined_temple', 11, 'red', 'wine')
def _(s):
    h = 9; s.put(CROWN, 44, 26 - 2 * s.wave(1), 1.25 * (1 + 0.14 * s.pop(h, 5)), glow='gold', gain=0.25)
    for i in range(4):
        a = (s.f - h - i * 1.6) / 7.0
        if 0 <= a <= 1: s.ring(44, 28, 8 + a * 52, 'red', 1 - a, 2.2 - 1.4 * a, 0.62)
    if h <= s.f < h + 3:
        for i in range(8): a = i * math.pi / 4 + 0.3; s.ray(44, 28, 44 + math.cos(a) * 50, 28 + math.sin(a) * 34, 1.2, 'wine', 0.7)
    s.gather(2, 7, 44, 26, 'red', 20, 30)
    for i, x in enumerate((12, 28, 60, 76)): d = s.hold(h + 2 + i % 2, h + 4 + i % 2, 20, 23); s.put('E wine 16,20 8,9; E white 13,18 2,2.6; E white 19,18 2,2.6; e ink 13,18.6 .9; e ink 19,18.6 .9; P wine 10,12 9,5 14,11; P wine 22,12 23,5 18,11', x, 49 + 3 * d, 0.62, (1.5 if x > 44 else -1.5) * d, a=1 - 0.4 * d)
    s.hit(h, 44, 28, 'red', 18, 16, 28, 1, 3)


@art('m_fruta_maldita', 'sea_cliff', 13, 'purple', 'teal')
def _(s):
    s.put('P stone 5,24 27,24 24,31 8,31; r grey 4,22 28,24', 30, 46, 1.0); y = 27 + s.wave(1); keep = s.c.x >= 0; k = s.hold(8, 9, 20, 23)
    if k > 0.5: keep = ~(s.c.disc(42, y - 6, 6) | s.c.disc(45, y + 2, 5) | s.c.disc(37, y - 11, 4))
    s.put('E purple 16,19 11.5,10.5; a pink 10,16 2.6 0,300 .8; a pink 18,14 2.6 0,300 .8; a pink 14,23 2.6 0,300 .8; a pink 23,21 2.2 0,300 .8; L green 16,9 15,4 19,2 1.1; P green 19,3 27,0 28,6 21,8', 30, y, 1.25, keep=keep, glow='purple', gain=0.2)
    s.hit(8, 42, y - 4, 'purple', 14, 14, 18, 1, 1); u = s.go(9, 14, ease_out); s.trail(42, y, 68, 26, min(1.2, (s.f - 9) / 4.0) if s.f >= 9 else -1, 'purple', 6, 2); s.card(lerp(44, 68, u), lerp(y, 28, u), 'power', 1.45 * s.hold(9, 13, 20, 23), 0.1, lit=0.7); s.hit(13, 68, 28, 'pink', 16, 14, 22)
    for i in range(3): s.ring(68, 28, 15 + i * 4 + 2 * s.wave(1, i / 3.0), 'purple', 0.5 * s.hold(13, 15, 20, 22), 0.6)


@art('m_barajar_dos_mazos', 'gambling_den', 11, 'gold', 'purple')
def _(s):
    m = s.hold(3, 13, 18, 23)
    for i in range(12):
        side = 1 if i % 2 else -1; u = min(1.0, max(0.0, s.f - 2 - i * 0.7) / 4.0) * (1 - s.go(19, 23)); x = 44 + side * 21 * (1 - u); y = 48 - i * 1.7 - math.sin(u * math.pi) * 14; s.put('P %s 4,13 28,13 29,18 3,18; l gold 6,15.5 26,15.5 .5' % ('red' if side > 0 else 'blue'), x, y, 0.85, side * 0.5 * math.sin(u * math.pi))
    s.hit(13, 44, 36, 'gold', 16, 18, 26, 2, 1)
    for i in range(3): a = (s.f - 13 - i) / 6.0; s.card(44 + (i - 1) * 20, 30 - 14 * min(1, a), ('attack', 'skill', 'power')[i], 0.95 * s.hold(13 + i, 16 + i, 20, 23), (i - 1) * 0.25, 0.9, false=1.0)


@art('m_requiem', 'candle_crypt', 13, 'red', 'purple')
def _(s):
    h = 11; fx = (62, 78, 70)
    for i, y in enumerate((20, 36, 50)): s.foe(fx[i], y, h + 2 + i, r=6)
    f = 1 - 0.92 * s.hold(3, h, 20, 23)
    from warrior_pool_art import life_heart
    life_heart(s.c, s.g, 24, 30, 1.9 + 0.1 * s.pop(h, 4), f, crack=1 - f, beat=0.4 if s.f % 6 == 0 else 0.0); s.gather(4, 7, 24, 30, 'red', 18, 26)
    for i, y in enumerate((20, 36, 50)):
        u = (s.f - h - i * 0.7) / 3.0; s.trail(28, 30, fx[i], y, u, 'red', 7, 2.8, 5 - i * 5); s.hit(h + 2 + i, fx[i], y, 'red', 15, 14, 17, i, 1 + (i == 0))
        if h + 2 + i <= s.f < 21: s.put('X wine 16,16 11 2', fx[i], y, 0.7, a=0.9, glow='red', gain=0.3)
    s.hit(h, 24, 30, 'red', 14, 10, 18); s.put('E white 16,16 3', 24, 34, 0.7 * s.hold(h, h + 1, 20, 22), glow='white')


@art('a_jaque_mate', 'war_table', 12, 'gold', 'purple')
def _(s):
    for r in range(3):
        for q in range(9): x0 = 44 + (q - 4.5) * 12 * (1 + r * 0.12); s.c.put(s.c.poly([(x0, 46 + r * 6), (x0 + 12 * (1 + r * 0.12), 46 + r * 6), (x0 + 12 * (1 + r * 0.12) + (q - 4) * 0.7, 52 + r * 6), (x0 + (q - 4.5) * 0.7, 52 + r * 6)]), (0.82, 0.74, 0.58, 1) if (r + q) % 2 else (0.22, 0.14, 0.16, 1))
    h = 11; fall = s.go(h, h + 5, lambda t: t * t) * (1 - s.go(21, 23)); s.put(KING, 62 + 9 * fall, 36 + 9 * fall, 1.25, 1.45 * fall); k = s.go(3, 7) - s.go(8, h) * 1.0; m = s.go(7, h) * (1 - s.go(18, 23)); s.shadow(26 + 22 * m, 54, 9)
    s.put(QUEEN, 26 + 22 * m, 36 - 8 * s.hold(3, 7, 8, h), 1.3, -0.12 * s.hold(3, 7, 8, h) + 0.14 * s.pop(h, 4), glow='purple', gain=0.12); s.hit(h, 56, 32, 'gold', 20, 20, 24, 1, 2); s.put(CROWN, 74, 14 + 26 * s.go(h, h + 6, lambda t: t * t), 0.4 * s.hold(h, h + 1, 19, 22), s.f * 0.5)


@art('m_una_vez_mas', 'clock_tower', 13, 'cyan', 'gold')
def _(s):
    s.put('E gold 16,16 14; e paper 16,16 11; e ink 16,7 .9; e ink 25,16 .9; e ink 16,25 .9; e ink 7,16 .9', 44, 30, 1.35); a = -2 * math.pi * s.t * 2
    s.put('L dark 16,16 16,8 .8', 44, 30, 1.35, a); s.put('L red 16,16 16,10.5 1', 44, 30, 1.35, a / 2.0); s.put('E gold 16,16 2', 44, 30, 1.2); s.put('A cyan 16,16 13 130,410 1.6; P cyan 26,21 17.8,25.4 26.6,29.4', 44, 30, 1.95, -s.t * 2 * math.pi, glow='cyan', gain=0.7)
    for i in range(6):
        u = (s.t * 2 + i / 6.0) % 1; q = i * 1.05; x0, y0 = 44 + math.cos(q) * 56, 30 + math.sin(q) * 40; s.card(lerp(x0, 44, u), lerp(y0, 30, u), ('attack', 'skill', 'power')[i % 3], 0.75 * (1 - u * 0.7), u * 5, min(1.0, (1 - u) * 3) * min(1.0, u * 5))
    s.hit(12, 44, 30, 'cyan', 18, 14, 26)


@art('m_unidad_dobladora', 'alchemy_room', 12, 'gold', 'steel')
def _(s):
    k = s.hold(4, 11, 19, 23); s.shadow(44, 58, 26)
    for sx in (-1, 1):
        s.put('L steel 16,34 16,20 3; l iron 13,24 19,24 .6; l iron 13,29 19,29 .6; E iron 16,17 5; P steel 11,14 7,4 12,3 16,11; P steel 21,14 25,4 20,3 16,11', 44 + sx * (27 - 10 * k), 40 - 5 * k, 1.05, sx * -0.55 * k)
    n = 22; bend = 11 * k
    for i in range(n + 1): u = i / float(n) * 2 - 1; s.put('E %s 16,16 9; e white 13,12 3' % ('orange' if k > 0.6 and abs(u) < 0.5 else 'steel'), 44 + u * (28 - 9 * k), 26 - bend * (1 - u * u) + 3, 0.34)
    s.hit(11, 44, 17, 'gold', 16, 16, 22, 1, 1)
    for i, t in enumerate(('P red 16,4 26,16 20,16 20,27 12,27 12,16 6,16', 'P blue 6,5 26,5 26,17 16,28 6,17', 'E gold 16,16 9; e yellow 14,14 4')):
        q = s.hold(12 + i, 14 + i, 19, 22); x = 20 + i * 24
        for sg in (-1, 1): s.put(t, x + sg * 5 * q, 50, 0.42 * (0.7 + 0.3 * q) if s.f >= 12 + i else 0, glow='gold', gain=0.3, a=q)
    s.num('x2', 44, 9, 12, 21, 2)
