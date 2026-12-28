"""What stands in front of her in an event (Presentation/Scenes/EventTheatre): chests, wells, altars, doors... Drawn with the pencil box of the enemies (Tools/SpriteEnemies/kit.py).

    python props.py [name ...] [--preview out.png]     needs numpy and Pillow

Each one is a function of the time t (0..1, a loop) and of how much it has happened, k (0: as she finds it, 1: after her choice). The sheet has three rows of twelve cells: the loop before,
six cells of the change, the loop after -> Assets/Resources/Game/Events/<name>.png (figure and light) and <name>_halo.png (its glow, at half size).
"""
import hashlib, math, os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'SpriteEnemies'))
import kit; kit.canvas(128, 112, 64, 104)
from kit import *
OUT = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Events'); N, ACT = 12, 6
STONE = ramp('17131f', '2b2638', '453e56', '655c7a', '8c84a2', 'b9b3cb'); WOOD = ramp('1d1018', '3a2024', '5e3730', '8a5640', 'b98258', 'e0b07c'); GOLD = ramp('3a1a12', '7a4718', 'c0832a', 'f0bc48', 'ffe48a', 'fffbe0')
IRON = ramp('12121c', '272a3a', '454b62', '6f7a96', 'a8b4cc'); RED = ramp('22080f', '551322', '922232', 'cf4240', 'f28560'); BLUE = ramp('0d1230', '1b2860', '2f4c9c', '5284d4', '9cc8f8'); GREEN = ramp('0c1f18', '1c4228', '35703a', '68a446', 'b4da6c')
PURP = ramp('160b26', '32184e', '5a2f86', '8e58c4', 'cfa4f4'); BONE = ramp('2c2230', '65564e', 'a4927a', 'd8c9a4', 'f8f0d8'); PAPER = ramp('4a3428', '94765a', 'd0b890', 'f0e2c0', 'fffaea'); GLASS = ramp('16305a', '2f6a9c', '5cb0d4', 'a8e4f0', 'f2ffff'); SKIN = ramp('33131a', '6e2a30', 'a84a48', 'd87c68', 'f6b49a')
SUN = ramp('6a2408', 'c05a10', 'f49a28', 'ffd65c', 'fff8d0'); SOUL = ramp('0c3a4a', '16788a', '3cc4c4', 'a4f4e0', 'ffffff'); JADE = ramp('0c3a24', '1c7a40', '4cc46a', 'b4f4a0', 'ffffff')
P = lambda x, y: (CX + x, GROUND - y)
S = lambda t, k=0., n=1: math.sin(tau * (t * n + k))
def pts(*q): return [P(*a) for a in q]
def rect(f, x0, y0, x1, y1, r, v=.55, gx=.2, gy=.2, line=None): return f.slab(pts((x0, y1), (x1, y1), (x1, y0), (x0, y0)), r, v, gx, gy, line)
def seg(f, a, b, w, r, lo=0.): f.limb([P(*a), P((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), P(*b)], (w, w, w), r, lo, n=20)
def line(f, a, b, c, w=.6): f.stroke([P(*a), P(*b)], c, w)
def flame(f, x, y, h, w, t, r=FIRE, k=1.): q = P(x, y); f.glow(np.maximum(tongue(q[0], q[1], h, w, 2 * S(t), t) * k, tongue(q[0] + w * .5, q[1], h * .6, w * .6, -2 * S(t, .3), t + .4) * .8 * k), r)
def air(f, hot, r):                                           # light with no pixels of its own: it only goes to the glow sheet
    if not hasattr(f, 'soft'): f.soft = np.zeros((H, W, 3), np.float32)
    f.soft += np.clip(hot, 0, 1)[..., None] * np.array(r[-2], np.float32)
def aura(f, x, y, rad, k, r=ARCANE, n=9, t=0.):                 # sparks that come and go round a point
    sparks(f, [(P(x, y)[0] + math.cos(j * 2.4 + tau * t * (1 if j % 2 else -1) * .33) * rad * (.55 + .45 * ((j * 7) % 5) / 4), P(x, y)[1] + math.sin(j * 2.4 + tau * t * (1 if j % 2 else -1) * .33) * rad * .7 * (.55 + .45 * ((j * 3) % 4) / 3), (.4 + 1.1 * abs(S(t, j * .13))) * k) for j in range(n)], r)
def beam(f, x, y, w, h, k, r=SUN, t=0.):                         # light that rises out of something
    X0, Y0 = P(x, y); u = np.clip((Y0 - Y) / h, 0, 1); d = np.abs(X - X0) / (w * (1 + .5 * u)); st = .72 + .28 * np.sin((X - X0) * .55 + 1.2 * S(t) + 2); air(f, np.where((Y < Y0) & (u < 1) & (d < 1), k * .85 * (1 - u) ** .9 * np.clip((1 - d) * 2.2, 0, 1) * st, 0), r)
def coins(f, L, r=GOLD):
    for x, y, a in L: q = P(x, y); f.orb(q[0], q[1], 3., max(1., 1.6 * a), r, .12)
def pile(f, x, w, h, n=16, seed=3):
    for i in range(n): j = (i * 7919 + seed * 31) % 97 / 97; u = (i + .5) / n * 2 - 1; y = h * max(0, 1 - u * u) * (.25 + .75 * j); coins(f, [(x + u * w, 1.6 + y, 1.)])
def bricks(f, m, x0, y0, w, h, c, off=0):
    q = (np.abs((GROUND - Y - y0) % h) < 1.) | (np.abs(((X - CX - x0) + ((GROUND - Y - y0) // h) % 2 * w / 2) % w) < 1.); f.flat(m & q & f.solid, c)
def rays(f, x, y, R, k, r=SUN, t=0., n=10):
    q = P(x, y); an = np.arctan2(Y - q[1], X - q[0]); d = np.hypot(X - q[0], Y - q[1]) / R; air(f, np.where(d < 1, k * .8 * np.clip((np.cos(an * n + tau * t) - .1) * 1.4, 0, 1) * np.clip(1 - d, 0, 1) ** .8, 0), r)

def chest(f, t, k):
    br = S(t) * (1 - k); o = k
    if o > .05: beam(f, 0, 24, 20, 60, o, SUN, t)
    rect(f, -26, 0, 26, 22, WOOD, .5); [seg(f, (-25, y), (25, y), .5, WOOD, -.4) for y in (7, 14)]
    if o > .2: pile(f, 0, 20, 7 * o, 14); [f.orb(P(x, 24 + y)[0], P(x, 24 + y)[1], 3, 1.7, GOLD, .15) for x, y in ((-14, 1), (-6, 3), (3, 4), (11, 2), (18, 0), (-2, 1))]
    h = 14 + 2.4 * br; lift = 20 * o
    if o < .5: f.form(pts((-27, 21), (-26, 24 + h), (-14, 27 + h + lift), (0, 28 + h + lift), (14, 27 + h + lift), (26, 24 + h), (27, 21 + lift * .3)), WOOD, 8, .1)
    else: f.form(pts((-27, 24), (-29, 44), (-16, 50), (0, 51), (16, 50), (29, 44), (27, 24), (24, 29), (0, 36), (-24, 29)), WOOD, 5, -.05)
    for x in (-20, 0, 20): rect(f, x - 3, 0, x + 3, 22, IRON, .6) if x else None
    if o < .5: [f.limb(pts((x, 22), (x, 26 + h * .8 + lift * .6)), (2.6, 2.4), IRON, .1, n=10) for x in (-20, 20)]
    rect(f, -5, 13, 5, 23 + .4 * br, GOLD, .7); f.flat(np.hypot(X - P(0, 18)[0], Y - P(0, 18)[1]) < 1.6, GOLD[0])
    if o < .3: f.smoke([(P(31 + 5 * S(t, .2), 26 + 6 * t)[0], P(0, 26 + 8 * t)[1], 2.6 * (1 - t), .9)], SMOKE)
def well(f, t, k):
    m = f.form(pts((-30, 0), (-32, 12), (-29, 24), (0, 27), (29, 24), (32, 12), (30, 0)), STONE, 9, .02); bricks(f, m, 0, 0, 13, 7, STONE[0])
    q = P(0, 25); e = ((X - q[0]) / 28) ** 2 + ((Y - q[1]) / 6.5) ** 2; f.part(e < 1, STONE, .85 - e * .1); i = ((X - q[0]) / 22) ** 2 + ((Y - q[1]) / 4.4) ** 2 < 1; f.flat(i, (8, 6, 16))
    f.glow(np.where(i, (.3 + .5 * k + .12 * S(t)) * (1.1 - ((X - q[0]) / 22) ** 2), 0), ARCANE); beam(f, 0, 27, 17, 40 + 34 * k, .35 + .6 * k, ARCANE, t)
    for x in (-27, 27): rect(f, x - 2.5, 20, x + 2.5, 66, WOOD, .5)
    f.form(pts((-37, 64), (0, 86), (37, 64), (34, 60), (0, 78), (-34, 60)), WOOD, 5, .04, soft=False); f.form(pts((-36, 64), (0, 85), (36, 64)), RED, 7, -.02, soft=False); [line(f, (-33 + j * 11, 65), (-22 + j * 7.3, 73), RED[0], .5) for j in range(6)]
    seg(f, (-25, 60), (25, 60), 2.2, WOOD, .1); b = 43 + 2 * S(t); seg(f, (5, 60), (5 + S(t), b + 6), .5, BONE); f.form(pts((-1 + S(t), b + 7), (11 + S(t), b + 7), (9 + S(t), b - 4), (1 + S(t), b - 4)), WOOD, 4, .1); aura(f, 0, 44, 26, .5 + k, ARCANE, 8, t)
def altar(f, t, k):
    m = rect(f, -30, 0, 30, 9, STONE, .5); rect(f, -22, 9, 22, 30, STONE, .42); rect(f, -29, 30, 29, 38, STONE, .7)
    for x in (-14, 0, 14): rect(f, x - 3, 13, x + 3, 27, STONE, .22)
    f.stroke(pts((-2, 38), (-1, 28), (-3, 16), (-2, 4)), RED[2], 1.3); q = P(0, 42); f.form(pts((-13, 47), (-9, 40), (0, 37), (9, 40), (13, 47)), GOLD, 5, .06); f.flat(((X - q[0]) / 11.5) ** 2 + ((Y - q[1] + 5) / 2.6) ** 2 < 1, RED[2])
    for x in (-24, 24): rect(f, x - 2.4, 38, x + 2.4, 50 + (x > 0) * 4, BONE, .75); flame(f, x, 50 + (x > 0) * 4, 11 + 2 * S(t, x * .01), 2.6, t + x * .1)
    flame(f, 0, 46, 6 + 34 * k + 2 * S(t), 4 + 8 * k, t, HEXED, .5 + .5 * k); aura(f, 0, 60, 24, .3 + k, HEXED, 8, t)
def mirror(f, t, k):
    f.form(pts((-16, 0), (-10, 6), (10, 6), (16, 0)), GOLD, 4); q = P(0, 46); d = ((X - q[0]) / 25) ** 2 + ((Y - q[1]) / 40) ** 2; f.part(d < 1, GOLD, relief(d < 1, 6) + .05); g = ((X - q[0]) / 20) ** 2 + ((Y - q[1]) / 34.5) ** 2 < 1
    f.ink(g, PURP, .42 + .2 * np.sin((X + Y) * .12 + tau * t) * .5 + .18 * (GROUND - Y - 46) / 40, .6); sh = g & (np.abs((X - q[0]) + (Y - q[1]) * .5 - 26 * S(t * .5) * 0 - 6) < 4); f.ink(sh & CHECK, PURP, np.full(X.shape, .95), 0)
    fg = g & (((X - q[0] - 1) / 6) ** 2 + ((Y - q[1] - 4) / 6.5) ** 2 < 1); bd = g & (np.abs(X - q[0] - 1) < 5 + (Y - q[1] - 10) * .32) & (Y > q[1] + 9); f.flat((fg | bd), PURP[0]); f.eye(q[0] - 1.6, q[1] + 3, 1.4, 1.4, ARCANE, 1.); f.eye(q[0] + 3.4, q[1] + 3, 1.4, 1.4, ARCANE, 1.)
    [f.orb(*P(x, y), 3.4, 3.4, RED, .15) for x, y in ((0, 87), (-23, 62), (23, 62), (-23, 30), (23, 30))]; aura(f, 0, 46, 34, .6 + k, ARCANE, 10, t)
    if k > .1: f.glow(np.where(g & CHECK, k * .75 * (1.1 - d), 0), ARCANE); rays(f, 0, 46, 58, k, ARCANE, t)
def door(f, t, k):
    m = f.form(pts((-36, 0), (-36, 52), (-28, 76), (0, 90), (28, 76), (36, 52), (36, 0)), SKIN, 10, -.12, tex=.3); b = 1 + .05 * S(t) + .1 * k; inn = ring(pts((-22 * b, 0), (-23 * b, 48), (-14 * b, 66), (0, 74), (14 * b, 66), (23 * b, 48), (22 * b, 0))); f.flat(inn, (18, 4, 14))
    f.glow(np.where(inn, (.25 + .12 * S(t) + .6 * k) * np.clip((GROUND - Y) / 60, .2, 1), 0), HEXED)
    for sd in (-1, 1): [f.form(pts((sd * 23 * b, 14 + j * 11), (sd * (13 - 3 * k - j % 2 * 2) * b, 17 + j * 11), (sd * 23 * b, 21 + j * 11)), BONE, 3, .1, soft=False) for j in range(4)]
    f.form(pts((-10, 26), (-13, 12), (-15, 2), (-20, -1), (20, -1), (15, 2), (13, 12), (10, 26), (0, 30)), RED, 8, .1 + .03 * S(t)); line(f, (0, 27), (0, 1), RED[1], .7); f.eye(*P(-14, 76), 4.4, 3.4, HEXED, .4 + .6 * abs(S(t * .5)) + k * .4); f.eye(*P(14, 76), 4.4, 3.4, HEXED, .4 + .6 * abs(S(t * .5)) + k * .4); f.orb(*P(0, 84), 5 + S(t, 0, 2), 5 + S(t, 0, 2), RED, .15)
def bell(f, t, k):
    for x in (-32, 32): rect(f, x - 3, 0, x + 3, 84, WOOD, .5)
    seg(f, (-38, 84), (38, 84), 3.4, WOOD, .08); a = (.16 + .3 * k) * S(t); c, s = math.cos(a), math.sin(a); Q = lambda x, y: P(x * c - (y - 80) * s, 80 + x * s + (y - 80) * c)
    f.limb([Q(0, 80), Q(0, 70)], (2.4, 2.4), IRON, n=8); f.orb(*Q(3 * S(t, .1), 24), 4.6, 4.6, IRON, .1); f.form([Q(-6, 72), Q(0, 74), Q(6, 72), Q(13, 60), Q(16, 42), Q(23, 30), Q(21, 27), Q(-21, 27), Q(-23, 30), Q(-16, 42), Q(-13, 60)], GOLD, 10, .02); f.stroke([Q(-17, 40), Q(0, 37), Q(17, 40)], GOLD[1], .8); f.stroke([Q(-13, 58), Q(0, 56), Q(13, 58)], GOLD[1], .8)
    for j in range(3): u = (t + j / 3) % 1; q = P(0, 44); d = np.hypot((X - q[0]) * .9, Y - q[1]); air(f, np.where(np.abs(d - 24 - u * 40) < 1.6, (.4 + .5 * k) * (1 - u), 0), SOUL)
def urns(f, t, k):
    def urn(x, h, w, r, lid, j=0):
        f.form(pts((x - w * .5, 0), (x - w, h * .45), (x - w * .8, h * .75), (x - w * .45, h * .86), (x - w * .6, h), (x + w * .6, h), (x + w * .45, h * .86), (x + w * .8, h * .75), (x + w, h * .45), (x + w * .5, 0)), r, 8, .02); [f.stroke(pts((x - w * q, h * y), (x, h * y - 2), (x + w * q, h * y)), r[1], .8) for q, y in ((.95, .5), (.93, .38))]
        if lid: f.form(pts((x - w * .66, h + j), (x - w * .3, h + 5 + j), (x, h + 7 + j), (x + w * .3, h + 5 + j), (x + w * .66, h + j)), r, 4, .1); f.orb(*P(x, h + 8 + j), 2, 2, GOLD, .1)
    jump = 3 * max(0, S(t, 0, 2)) * (t < .5); urn(26, 44, 14, PURP, k < .5, jump); urn(-27, 36, 13, STONE, True); urn(-1, 27, 13, RED, True)
    f.form(pts((-34, 24), (-20, 24), (-20, 17), (-34, 17)), PAPER, 2, .1, soft=False); f.form(pts((-7, 17), (6, 17), (6, 11), (-7, 11)), PAPER, 2, .1, soft=False); line(f, (-32, 21), (-23, 21), PAPER[0]); line(f, (-5, 14), (3, 14), PAPER[0]); f.form(pts((19, 27), (33, 28), (33, 20), (19, 19)), PAPER, 2, .1, soft=False); line(f, (21, 24), (31, 24), RED[2], .8)
    if k > .2: beam(f, 26, 44, 9, 40, k, SUN, t); coins(f, [(18 + j * 3.2, 45 + (j % 3) * 2, 1) for j in range(6)]); aura(f, 26, 60, 18, k, SUN, 8, t)
def table(f, t, k):
    for x in (-34, 34): rect(f, x - 3, 0, x + 3, 26, WOOD, .35)
    f.robe(pts((-42, 32), (0, 32), (42, 32)), pts((-44, 10), (-20, 7), (0, 10), (20, 7), (44, 10)), RED, 9, .0); f.form(pts((-44, 34), (-42, 30), (42, 30), (44, 34)), RED, 3, .2)
    seg(f, (-28, 34), (-28, 46), 1.4, GOLD, .1); [rect(f, -28 + j - 1.6, 46 - abs(j) * .4, -28 + j + 1.6, 54, BONE, .8) for j in (-7, 0, 7)]; seg(f, (-35, 45), (-21, 45), 1.1, GOLD, .1); [flame(f, -28 + j, 54, 8 + S(t, j * .1), 2, t + j) for j in (-7, 0, 7)]
    f.form(pts((8, 34), (14, 35), (32, 35), (38, 34), (36, 38), (10, 38)), PAPER, 3, .15); line(f, (13, 37), (22, 37), PAPER[0]); seg(f, (30, 38), (37, 50 + S(t)), 1, BONE, .2); f.form(pts((-9, 34), (-9, 38), (-4, 44), (4, 44), (9, 38), (9, 34)), GOLD, 5, .06); f.smoke([(P(3 * S(t + j * .3), 47 + 14 * ((t + j * .33) % 1))[0], P(0, 47 + 14 * ((t + j * .33) % 1))[1], 2.8 * (1 - (t + j * .33) % 1), 1.1) for j in range(3)], SMOKE)
    if k > .1: beam(f, 0, 44, 13, 46, k, SUN, t); aura(f, 0, 56, 26, k, SUN, 9, t)
def fire(f, t, k):
    for x, a in ((-22, 0), (-12, 1), (0, 0), (12, 1), (22, 0)): f.orb(*P(x, 3 + a), 7, 5, STONE, .0)
    seg(f, (-16, 5), (14, 12), 3.4, WOOD, .05); seg(f, (16, 5), (-13, 12), 3.4, WOOD, .0); h = 34 + 22 * k; hot = np.zeros(X.shape)
    for j, (x, q, w) in enumerate(((-9, .62, 7), (9, .7, 7), (0, 1., 10))): z = P(x, 9); hot = np.maximum(hot, tongue(z[0], z[1], h * q * (1 + .08 * S(t, j * .3, 2)), w, 3 * S(t, j * .2), t + j * .3))
    f.glow(hot, FIRE); sparks(f, [(P(14 * S(j * .37) + 4 * S(t, j * .2), 20 + ((t + j / 7) % 1) * 66)[0], P(0, 20 + ((t + j / 7) % 1) * 66)[1], 1.3 * (1 - (t + j / 7) % 1)) for j in range(7)], FIRE)
def statue(f, t, k):
    rect(f, -24, 0, 24, 8, STONE, .5); rect(f, -20, 8, 20, 14, STONE, .62); f.robe(pts((-9, 60), (0, 62), (9, 60)), pts((-17, 14), (-6, 13), (6, 13), (17, 14)), STONE, 7, .06); f.form(pts((-12, 62), (-6, 68), (6, 68), (12, 62), (10, 50), (-10, 50)), STONE, 6, .06)
    f.limb(pts((-10, 63), (-15, 52), (-3, 48)), (4, 3.4, 2.6), STONE, .1); f.limb(pts((10, 63), (15, 52), (3, 48)), (4, 3.4, 2.6), STONE, .02); f.form(pts((-10, 66), (-10, 80), (0, 87), (10, 80), (10, 66), (6, 60), (-6, 60)), STONE, 5, -.06); f.orb(*P(0, 74), 6.6, 8, STONE, .14); [f.form(pts((j * 5 - 2, 85), (j * 5, 93 - abs(j)), (j * 5 + 2, 85)), GOLD, 2, .1, soft=False) for j in (-1, 0, 1)]
    line(f, (-4, 74), (-1.6, 73), STONE[0], .6); line(f, (4, 74), (1.6, 73), STONE[0], .6); line(f, (-1.6, 69), (1.6, 69), STONE[0], .5); f.form(pts((-12, 22), (-8, 15), (8, 15), (12, 22)), GOLD, 4, .02)
    for j in range(4): u = (t + j / 4) % 1; x = -3 if j % 2 else 3; sparks(f, [(P(x, 0)[0], P(0, 72 - 50 * u * u)[1], 1.4)], FROST)
    if k > .1: beam(f, 0, 21, 10, 70, k, FROST, t); aura(f, 0, 60, 30, k, FROST, 10, t)
def lantern(f, t, k):
    f.orb(*P(0, 4), 18, 4.5, STONE, -.1); a = .12 * S(t) * (1 - k); y0 = 14 * k + 2 * S(t) * k; Q = lambda x, y: P(x * math.cos(a) - y * math.sin(a), y0 + 6 + x * math.sin(a) + y * math.cos(a))
    f.limb([Q(-9, 36), Q(-7, 48), Q(0, 52), Q(7, 48), Q(9, 36)], (1.2, 1.2, 1.2), IRON, .2); f.form([Q(-13, 0), Q(-13, 5), Q(13, 5), Q(13, 0)], IRON, 3, .1); f.form([Q(-11, 32), Q(-5, 40), Q(5, 40), Q(11, 32)], IRON, 4, .1); g = poly([Q(-9, 5), Q(9, 5), Q(9, 32), Q(-9, 32)]); f.flat(g, (40, 20, 12)); q = Q(0, 8); f.glow(np.where(g, np.maximum(tongue(q[0], q[1], 20 + 2 * S(t, 0, 2), 6, 2 * S(t), t), .3), 0), FIRE)
    for x in (-10, 0, 10): f.limb([Q(x, 4), Q(x, 33)], (.9 if x else .5,) * 2, IRON, .1, n=16)
    z = P(0, 24 + y0); d = np.hypot(X - z[0], Y - z[1]); air(f, np.clip(1 - d / (40 + 14 * k), 0, 1) ** 1.5 * (.6 + .3 * k), FIRE); aura(f, 0, 26 + y0, 34, .5 + k * .6, FIRE, 8, t)
def egg(f, t, k):
    sh = 1.6 * S(t, 0, 4) * (t < .4); f.form(pts((-24, 4), (-30, 11), (-18, 9), (0, 6), (18, 9), (30, 11), (24, 4), (16, -1), (-16, -1)), WOOD, 5, .0, tex=.4); [f.stroke(pts((-26 + j * 8, 9), (-20 + j * 8, 3)), WOOD[4 if j % 2 else 0], .7) for j in range(6)]
    cop = ramp('2c1016', '6a2c1e', 'b05c30', 'e49a58', 'ffdca0'); m = f.form(pts((-20 + sh, 24), (-17 + sh, 42), (-8 + sh * 1.4, 56), (0 + sh * 1.5, 59), (8 + sh * 1.4, 56), (17 + sh, 42), (20 + sh, 24), (13, 9), (0, 5), (-13, 9)), cop, 13, .02); q = P(sh, 30); band = m & (np.abs(Y - q[1] - ((X - q[0]) / 20) ** 2 * -3) < 3.4); f.ink(band, GOLD, .55 - (X - q[0]) * .012, .4); [f.orb(*P(sh + x, 30 + x * x * .006), 1.3, 1.3, IRON, .1) for x in (-14, -7, 0, 7, 14)]
    if k > .05: f.glow(np.where(tube([P(-12, 40), P(-5, 46), P(-1, 38), P(6, 45), P(13, 40)], (1.6 * k,) * 3, 40)[0] & m, .5 + .5 * k, 0), SUN); beam(f, 0, 44, 14, 46, k, SUN, t)
    aura(f, 0, 34, 34, .4 + k, SUN, 8, t)
def cage(f, t, k):
    rect(f, -20, 0, 20, 5, IRON, .6); b = max(0, S(t, 0, 2)) * 1.4; by = 26 + b
    if k < .5: seg(f, (-15, 18), (15, 18), 1.2, WOOD)
    y1 = by + 26 * max(0, k - .4); coal = ramp('0c0a12', '1d1a28', '34303f', '5a5262') if k < .5 else SUN; f.orb(*P(0, y1), 8.5, 9.5, coal, .05); f.orb(*P(-5, y1 + 11), 6, 5.6, coal, .1); f.form(pts((-10, y1 + 12), (-17, y1 + 10), (-10, y1 + 8)), GOLD, 2, .1, soft=False); f.eye(*P(-7, y1 + 12), 1.8, 1.8, FIRE, 1.)
    w = 10 * k + 3 * S(t, 0, 2) * (k > .5); f.form(pts((3, y1 + 6), (18 + w, y1 + 12 + w), (12 + w * .4, y1 - 2), (4, y1 - 6)), coal, 4, -.04); f.form(pts((6, y1 - 6), (14, y1 - 16), (3, y1 - 10)), coal, 3, -.08)
    if k > .4: flame(f, 2, y1 - 6, 30 * k, 9, t, FIRE, k); aura(f, 0, y1, 34, k, FIRE, 10, t)
    for x in range(-18, 19, 6): f.limb(pts((x, 4), (x, 34), (x * .8, 48), (0, 60)), (1., 1., 1., .8), IRON, .2 if x < 0 else .05, n=26) if k < .4 or abs(x) > 10 else None
    f.orb(*P(0, 62), 3, 3, IRON, .1)
def clock(f, t, k):
    rect(f, -22, 0, 22, 8, WOOD, .5); rect(f, -17, 8, 17, 62, WOOD, .42); f.form(pts((-24, 60), (-24, 78), (-12, 90), (0, 94), (12, 90), (24, 78), (24, 60)), WOOD, 7, .08); q = P(0, 74); d = np.hypot(X - q[0], Y - q[1]); f.part(d < 17, GOLD, .6 - (X - q[0]) * .01); f.part(d < 13.5, PAPER, .85 - d * .015)
    for j in range(12): a = j * tau / 12; f.flat(np.hypot(X - q[0] - math.cos(a) * 11, Y - q[1] - math.sin(a) * 11) < .9, WOOD[1])
    a1 = tau * (t * (1 - 3 * k)) - 1.57; a2 = tau * t / 12 - .4; f.stroke([q, (q[0] + math.cos(a1) * 10, q[1] + math.sin(a1) * 10)], WOOD[0], .9); f.stroke([q, (q[0] + math.cos(a2) * 7, q[1] + math.sin(a2) * 7)], RED[2], 1.1)
    g = poly(pts((-11, 14), (11, 14), (11, 54), (-11, 54))); f.flat(g, (16, 8, 14)); x = 6 * S(t); f.limb([P(0, 54), P(x, 26)], (.8, .8), GOLD, .1, n=16); f.orb(*P(x, 24), 5.4, 5.4, GOLD, .1)
    if k > .1: d2 = np.hypot(X - q[0], Y - q[1]); air(f, np.where(np.abs(d2 - 22 - 20 * t) < 1.6, k * .9 * (1 - t), 0), ARCANE)
    aura(f, 0, 60, 38, .5 + .8 * k, ARCANE, 10, t)
def organ(f, t, k):
    rect(f, -44, 0, 44, 26, STONE, .4); H_ = (40, 52, 64, 76, 88, 76, 64, 52, 40)
    for j, h in enumerate(H_): x = (j - 4) * 9.4; b = (1 + .4 * k) * max(0, S(t, j * .11)); rect(f, x - 4, 24, x + 4, h, GLASS, .5 + .12 * b, .6); f.form(pts((x - 4.6, h), (x, h + 5), (x + 4.6, h)), GLASS, 3, .2, soft=False); f.flat(np.hypot((X - P(x, 0)[0]) / 2.4, (Y - P(0, 32)[1]) / 3) < 1, GLASS[0]); sparks(f, [(P(x, 0)[0], P(0, h + 8 + 10 * b)[1], 1.5 * b)], FROST)
    rect(f, -30, 24, 30, 30, BONE, .85); [rect(f, x, 26, x + 2.4, 30, IRON, .1) for x in range(-27, 28, 6)]; rect(f, -2.5, 23, 2.5, 30, IRON, .0) if k < .5 else f.glow(np.where(poly(pts((-3, 23), (3, 23), (3, 30), (-3, 30))), .9, 0), HEXED)
    if k > .1: beam(f, 0, 60, 40, 44, k, FROST, t)
def pool(f, t, k):
    q = P(0, 8); d = ((X - q[0]) / 46) ** 2 + ((Y - q[1]) / 12) ** 2; f.part(d < 1, STONE, .62 - .2 * (Y - q[1]) / 12 + .1 * np.sin(X * .7)); w = ((X - q[0]) / 40) ** 2 + ((Y - q[1]) / 9) ** 2; m = w < 1; f.ink(m, BLUE, .38 + .22 * np.sin(np.sqrt(w) * 15 - tau * t) * (1 - w * .4) + .16 * (1 - w), .7)
    for j in range(5): u = (t + j * .2) % 1; x = -30 + 15 * j; f.glow(np.where(m & (np.abs(np.hypot((X - P(x, 0)[0]) / 3.4, Y - q[1] - 2 * S(j * .3)) - 4 * u) < .5), .7 * (1 - u), 0), FROST)
    for x, h in ((-44, 16), (-40, 24), (44, 20), (39, 13)): f.limb(pts((x, 4), (x + 1, h * .6), (x + 3 * S(t, x * .1), h)), (1.4, 1.1, .5), GREEN, .1, n=14)
    beam(f, 0, 12, 34, 30 + 44 * k, .35 + .5 * k, FROST, t); aura(f, 0, 34, 36, .5 + k, FROST, 11, t)
def stall(f, t, k):
    for x in (-42, 42): rect(f, x - 2.4, 0, x + 2.4, 72, WOOD, .5)
    rect(f, -44, 0, 44, 26, WOOD, .4); rect(f, -47, 26, 47, 31, WOOD, .7); [seg(f, (-42, y), (42, y), .5, WOOD, -.4) for y in (9, 18)]
    for j in range(8): x = -48 + j * 12; w = 1.2 * S(t, j * .1); f.form(pts((x, 74), (x + 12, 74), (x + 12, 62 + w), (x + 6, 57 + w), (x, 62 + w)), RED if j % 2 else BONE, 3, .06 + .02 * w, soft=False)
    seg(f, (-48, 75), (48, 75), 2, WOOD, .1)
    for x, h, r in ((-34, 13, JADE), (-23, 17, BLUE), (-12, 11, HEXED), (0, 15, PURP), (12, 12, SUN), (23, 17, GREEN), (34, 11, RED)): f.form(pts((x - 4, 31), (x - 4.4, 31 + h * .5), (x - 1.6, 31 + h * .72), (x - 1.6, 31 + h), (x + 1.6, 31 + h), (x + 1.6, 31 + h * .72), (x + 4.4, 31 + h * .5), (x + 4, 31)), r, 4, .0); f.flat(np.hypot(X - P(x - 1.6, 0)[0], Y - P(0, 31 + h * .4)[1]) < .9, (255, 255, 255))
    f.limb(pts((-20, 57), (-20, 53)), (.6, .6), IRON, n=6); z = P(-20, 50); f.glow(np.maximum(0, 1 - np.hypot(X - z[0], Y - z[1]) / 5) * (.9 + .1 * S(t, 0, 3)), FIRE); aura(f, 0, 48, 40, .3 + 1.2 * k, SUN, 9, t)
def books(f, t, k):
    rect(f, -36, 0, 36, 78, WOOD, .3); R = (RED, BLUE, GREEN, PURP, GOLD, BONE)
    for s, y in enumerate((5, 28, 51)):
        rect(f, -32, y, 32, y + 20, IRON, .02, 0, 0); x = -31; j = s * 3
        while x < 27: w = 4 + (j * 5) % 4; h = 13 + (j * 7) % 6; o = 0 if (j * 3 + s) % 7 or k < .3 else 0; rect(f, x, y, x + w, y + h, R[j % 6], .55 + .1 * (j % 2)); line(f, (x + 1, y + h * .7), (x + w - 1, y + h * .7), GOLD[3], .5); x += w + .6; j += 1
        rect(f, -34, y - 3, 34, y, WOOD, .7)
    f.form(pts((-39, 78), (-36, 83), (36, 83), (39, 78)), WOOD, 4, .15); b = 3 * S(t); u = 10 * k; z = 60 + b + u * .4                           # one of them reads itself
    if k < 2: f.form(pts((38 - 2, z), (22, z + 5), (12 - u, z + 9), (12 - u, z + 12), (24, z + 9), (38, z + 5), (52, z + 9), (62, z + 12), (62, z + 9), (52, z + 5)), RED, 3, .05); f.form(pts((38, z + 6), (26, z + 10), (15, z + 13), (15, z + 22 + S(t)), (27, z + 19), (38, z + 14), (49, z + 19), (61, z + 22 + S(t, .3)), (61, z + 13), (50, z + 10)), PAPER, 4, .1); [line(f, (19 + j * 0, z + 12 + j * 2.6), (34, z + 7 + j * 2.4), PAPER[1], .4) for j in (1, 2, 3)]; aura(f, 38, z + 16, 22, .6 + k, ARCANE, 9, t)
def coinsprop(f, t, k):
    cr = pts((-46, 3), (-20, 7), (-6, 4), (10, 9), (28, 5), (46, 6), (30, 1), (8, 2), (-10, 0), (-28, 2)); m = ring(cr); f.part(grow(grow(m)), STONE, .5); f.flat(m, (8, 5, 14)); f.glow(np.where(m, .35 + .1 * S(t) + .5 * k, 0), SUN)
    for j in range(9): x = -44 + j * 11; coins(f, [(x + 3 * S(j * .31), 11 + 3 * ((j * 5) % 3) - (2 if j % 2 else 0), 1.)])
    u = t; coins(f, [(12 + 6 * S(j * .4), 80 * (1 - ((t + j / 3) % 1) ** 2) + 6, abs(S(t, j * .2, 3)) + .3) for j in range(3)] if k < .5 else [(20 * S(j * .17), 10 + 60 * abs(math.sin(math.pi * ((t + j / 8) % 1))), abs(S(t, j * .2, 3)) + .3) for j in range(8)]); beam(f, 2, 7, 26, 36 + 30 * k, .4 + .5 * k, SUN, t)
def crown(f, t, k):
    rect(f, -22, 0, 22, 6, STONE, .5); rect(f, -14, 6, 14, 30, STONE, .4); rect(f, -19, 30, 19, 35, STONE, .65); f.form(pts((-20, 36), (-22, 42), (-14, 46), (14, 46), (22, 42), (20, 36)), PURP, 6, .1); [f.orb(*P(x, 37), 2, 2, GOLD, .1) for x in (-21, 21)]
    y = 47 + 1.6 * S(t) + 9 * k; f.form(pts((-15, y), (-17, y + 17), (-9, y + 9), (0, y + 21), (9, y + 9), (17, y + 17), (15, y)), GOLD, 5, .06, soft=False); rect(f, -15, y - 1, 15, y + 4, GOLD, .75); [f.orb(*P(x, y + h), 2.3, 2.3, r, .15) for x, h, r in ((-17, 18, RED), (0, 22, BLUE), (17, 18, RED), (-8, 2, GREEN), (0, 2, RED), (8, 2, GREEN))]; rays(f, 0, y + 8, 46, .5 + .6 * k, SUN, t); aura(f, 0, y + 10, 30, .6 + k, SUN, 9, t)
def violin(f, t, k):
    f.form(pts((-28, 0), (-24, 9), (24, 9), (28, 0)), WOOD, 4, -.1); f.form(pts((-26, 9), (-20, 13), (20, 13), (26, 9)), RED, 3, .05); b = 13 + 2 * S(t) + 10 * k; vio = ramp('2a0e10', '5e2214', '9a4420', 'd47c38', 'f8c078')
    f.form(pts((-3, b), (-13, b + 5), (-14, b + 15), (-8, b + 21), (-11, b + 28), (-9, b + 35), (0, b + 39), (9, b + 35), (11, b + 28), (8, b + 21), (14, b + 15), (13, b + 5), (3, b)), vio, 6, .06); rect(f, -2.4, b + 20, 2.4, b + 62, IRON, .3); f.orb(*P(0, b + 64), 3.6, 3.6, vio, .1); [f.orb(*P(x, b + y), 1.5, 1.5, IRON, .2) for x, y in ((-5, 60), (5, 62), (-5, 66))]
    for sd in (-1, 1): f.stroke(pts((sd * 7, b + 10), (sd * 5.6, b + 15), (sd * 7, b + 20)), vio[0], .7)
    [line(f, (x, b + 8), (x * .6, b + 58), PAPER[4], .4) for x in (-1.5, 0, 1.5)]; rect(f, -4, b + 7, 4, b + 9, BONE, .7); a = 6 * S(t) * (k > .3); f.limb(pts((-26 + a, b + 6), (22 + a, b + 26)), (.9, .9), WOOD, .3, n=26)
    for j in range(4): u = (t + j / 4) % 1; x, y = 18 + 14 * S(u + j * .3) * .6 + j * 3, b + 30 + 38 * u; z = P(x, y); f.glow(np.where((np.hypot((X - z[0]) / 2.6, (Y - z[1]) / 2) < 1) | (np.abs(X - z[0] - 2.2) < .6) & (Y < z[1]) & (Y > z[1] - 9), (.5 + .5 * k) * (1 - u), 0), ARCANE)
def compass(f, t, k):
    f.form(pts((-26, 0), (-22, 20), (-14, 28), (14, 28), (22, 20), (26, 0)), STONE, 8, .0, tex=.2); q = P(0, 48); d = np.hypot(X - q[0], (Y - q[1]) * 1.12); f.part(d < 25, GOLD, relief(d < 25, 6) + .05); f.part(d < 20, PAPER, .8 - d * .012); [f.flat(np.hypot(X - q[0] - math.cos(a) * 17, Y - q[1] - math.sin(a) * 15) < 1.1, WOOD[1]) for a in np.arange(8) * tau / 8]
    for a, r in ((-1.57 + .5 * S(t) * (1 - k), RED), (.6 + 1.2 * S(t, .3) * (1 - k) - 2.17 * k, BLUE)): u = (math.cos(a), math.sin(a) * .9); n = (-u[1] * 3, u[0] * 3); f.form([(q[0] + u[0] * 16, q[1] + u[1] * 16), (q[0] + n[0], q[1] + n[1]), (q[0] - u[0] * 10, q[1] - u[1] * 10), (q[0] - n[0], q[1] - n[1])], r, 3, .15, soft=False)
    f.orb(*q, 2.6, 2.6, GOLD, .15); f.orb(*P(0, 74), 4, 4, GOLD, .1); aura(f, 0, 50, 36, .6 + k, SOUL, 10, t)
    if k > .1: beam(f, 0, 72, 8, 36, k, SOUL, t)
def sun(f, t, k):
    q = P(0, 48 + 3 * S(t)); R = 25 + 4 * k + S(t); an = np.arctan2(Y - q[1], X - q[0]); d = np.hypot(X - q[0], Y - q[1]); cor = R + (7 + 4 * k) * (.5 + .5 * np.cos(an * 12 + tau * t)) ** 2 + 3 * (noise(np.cos(an) * 3 + 5, np.sin(an) * 3 + t * 0, 4)); f.glow(np.where(d < cor, np.clip(.42 + .5 * (cor - d) / 8, 0, .8), 0), SUN); f.orb(q[0], q[1], R - 2, R - 2, SUN, .22)
    o = .5 + .5 * k; [f.flat((((X - q[0] - x) / 3) ** 2 + ((Y - q[1] + 3) / (2.6 * o + .6)) ** 2 < 1), SUN[0]) for x in (-8, 8)]; f.stroke([(q[0] - 7, q[1] + 8), (q[0], q[1] + 9 + 3 * k), (q[0] + 7, q[1] + 8)], SUN[0], .9); [f.flat(np.hypot((X - q[0] - x) / 3, (Y - q[1] - 5) / 1.6) < 1, SUN[1]) for x in (-14, 14)]; rays(f, 0, 48, 62, .5 + .5 * k, SUN, t, 8)
def mountain(f, t, k):
    m = f.form(pts((-52, 0), (-44, 26), (-30, 44), (-20, 66), (-4, 84), (12, 76), (26, 56), (40, 34), (52, 0)), STONE, 14, .0, tex=.28); sn = m & (GROUND - Y > 66 + 4 * np.sin(X * .6)); f.ink(sn, BONE, .85 - (X - CX) * .008, .4); o = k
    for x in (-15, 15):
        q = P(x, 40); f.flat(((X - q[0]) / 8) ** 2 + ((Y - q[1]) / 4.6) ** 2 < 1, STONE[0])
        if o > .3: f.eye(q[0], q[1], 7, 4.4, FROST, o)
        else: f.stroke([(q[0] - 7, q[1] - 1), (q[0], q[1] + 2), (q[0] + 7, q[1] - 1)], STONE[4], .8)
    f.form(pts((-4, 42), (-8, 27), (0, 24), (8, 27), (4, 42)), STONE, 5, .12); b = 1.5 + 1.2 * S(t); f.stroke(pts((-14, 15), (0, 13 - b * .4), (14, 15)), STONE[0], 1.4 + .5 * b); [f.form(pts((x - 3, y), (x, y + 10), (x + 3, y)), GREEN, 3, .0, soft=False) for x, y in ((-40, 10), (-34, 16), (38, 12), (31, 20), (44, 4))]; aura(f, 0, 50, 44, .3 + k, SOUL, 9, t)
    if t < .7 and k < .3: q = P(30 + 14 * t, 70 + 16 * t); f.stroke([(q[0] - 3, q[1] - 3), (q[0] + 3, q[1] - 3), (q[0] - 3, q[1] + 3), (q[0] + 3, q[1] + 3)], BONE[3], .8, inside=np.ones(X.shape, bool))
def scales(f, t, k):
    f.form(pts((-18, 0), (-12, 7), (12, 7), (18, 0)), GOLD, 4); seg(f, (0, 6), (0, 74), 2.6, GOLD, .05); f.orb(*P(0, 78), 4.4, 4.4, RED, .15); a = .22 * S(t) * (1 - k) - .3 * k; c, s = math.cos(a), math.sin(a); L, R = (-32 * c, 70 - 32 * s), (32 * c, 70 + 32 * s); f.limb([P(*L), P(0, 72), P(*R)], (1.6, 2.4, 1.6), GOLD, .1)
    for (x, y), n in ((L, 0), (R, 1)):
        [f.limb([P(x, y), P(x + j, y - 26)], (.5, .5), GOLD, .1, n=14) for j in (-11, 11)]; f.form(pts((x - 13, y - 26), (x - 8, y - 33), (x + 8, y - 33), (x + 13, y - 26)), GOLD, 4, .04)
        if n: coins(f, [(x + j * 5, y - 24 + (j % 2) * 2, 1) for j in (-1, 0, 1)]); coins(f, [(x, y - 20, 1)])
        else: z = P(x, y - 22); f.orb(z[0], z[1], 5, 5, RED, .1 + .05 * S(t, 0, 2)); f.glow(np.maximum(0, .7 * (1 - np.hypot(X - z[0], Y - z[1]) / 9)) * (np.hypot(X - z[0], Y - z[1]) < 9) * ~f.solid, HEXED)
    aura(f, 0, 56, 38, .3 + k, SUN, 8, t)
def cauldron(f, t, k):
    [seg(f, (x, 0), (x * .8, 10), 2.6, IRON) for x in (-16, 16)]; [flame(f, x, 0, 12 + 2 * S(t, x * .1), 4, t + x * .13, SOUL) for x in (-9, 0, 9)]; f.form(pts((-24, 34), (-29, 22), (-22, 10), (0, 5), (22, 10), (29, 22), (24, 34)), IRON, 11, .02); q = P(0, 35); e = ((X - q[0]) / 27) ** 2 + ((Y - q[1]) / 6) ** 2; f.part(e < 1, IRON, .75); w = ((X - q[0]) / 23) ** 2 + ((Y - q[1]) / 4.4) ** 2 < 1; f.ink(w, GREEN, .55 + .2 * np.sin(X * .4 + tau * t), .6)
    for j in range(4): u = (t + j / 4) % 1; x = -15 + j * 10; f.orb(*P(x, 36 + 5 * u), .8 + 3 * u, .8 + 2.6 * u, GREEN, .3)
    a = 5 * S(t); seg(f, (a, 34), (18 + a, 62), 1.7, WOOD, .15); f.smoke([(P(8 * S(j * .3) + 6 * S(t, j * .2), 44 + 40 * ((t + j / 5) % 1))[0], P(0, 44 + 40 * ((t + j / 5) % 1))[1], (2 + 5 * ((t + j / 5) % 1)) * (1.1 - (t + j / 5) % 1), 1.) for j in range(5)], ramp('24402e', '3f6a44', '6c9a62', 'a4c890'))
    if k > .1: beam(f, 0, 38, 20, 50, k, JADE, t); aura(f, 0, 60, 30, k, JADE, 10, t)
def letter(f, t, k):
    y = 20 + 4 * S(t) + 8 * k; f.orb(*P(0, 2), 20 - 2 * S(t), 2.6, IRON, -.3); a = .1 + .05 * S(t, .2); c, s = math.cos(a), math.sin(a); Q = lambda u, v: P(u * c - v * s, y + 16 + u * s + v * c); f.form([Q(-28, -18), Q(28, -18), Q(28, 18), Q(-28, 18)], PAPER, 5, .1, soft=False)
    if k < .4: f.form([Q(-28, 18), Q(28, 18), Q(0, -4)], PAPER, 5, .2, soft=False)
    else: f.form([Q(-28, 18), Q(28, 18), Q(0, 40)], PAPER, 5, .0, soft=False); beam(f, 0, y + 36, 16, 40, k, SUN, t)
    f.stroke([Q(-27, -17), Q(-4, 1)], PAPER[1], .6); f.stroke([Q(27, -17), Q(4, 1)], PAPER[1], .6); f.orb(*Q(0, -1), 6, 6, RED, .15); f.stroke([Q(-2, 1), Q(0, -3), Q(2, 1)], RED[1], .7); aura(f, 0, y + 16, 38, .5 + k, SUN, 9, t)
def key(f, t, k):
    y = 26 + 4 * S(t) + 8 * k; a = .5 + .16 * S(t, .2); c, s = math.cos(a), math.sin(a); Q = lambda u, v: P(u * c - v * s, y + 20 + u * s + v * c); q = Q(0, 20); d = np.hypot(X - q[0], Y - q[1]); f.part((d < 12) & (d > 6), GLASS, .75 - (X - q[0]) * .03); f.limb([Q(0, 9), Q(0, -26)], (2.8, 2.6), GLASS, .15, n=24); [f.limb([Q(1, v), Q(10, v)], (2.2, 2.), GLASS, .1, n=10) for v in (-15, -23)]; f.orb(*Q(0, 8), 4, 3, GLASS, .2); f.flat(np.hypot(X - Q(-3, 24)[0], Y - Q(-3, 24)[1]) < 1.6, (255, 255, 255)); rays(f, 0, y + 20, 52, .4 + .7 * k, FROST, t, 8); aura(f, 0, y + 20, 38, .8 + k, FROST, 11, t); f.orb(*P(0, 2), 14 - 2 * S(t), 2, IRON, -.3)
def stairs(f, t, k):
    for j in range(7):
        y = 6 + j * 12; x = -46 + j * 13; b = 1.4 * S(t, j * .14); on = 1 if k > .4 or j < 5 else 0
        if on or CHECK is None: f.form(pts((x, y + b), (x + 24, y + b), (x + 28, y + 5 + b), (x + 5, y + 5 + b)), GLASS, 3, .12 + .05 * S(t, j * .1), soft=False); f.form(pts((x, y + b), (x + 24, y + b), (x + 23, y - 3 + b), (x + 1, y - 3 + b)), GLASS, 2, -.2, soft=False)
        else: m = poly(pts((x, y + b), (x + 24, y + b), (x + 28, y + 5 + b), (x + 5, y + 5 + b))); air(f, np.where(m, .45 + .15 * S(t, j * .3), 0), FROST)
    f.stroke(pts((4, 57 + S(t, .6)), (10, 54), (13, 59), (20, 55)), GLASS[0] if k < .5 else RED[3], .8); aura(f, 6, 50, 50, .6 + k, FROST, 14, t); beam(f, 38, 84, 14, 20, .3 + k * .6, FROST, t)
def tomb(f, t, k):
    f.form(pts((-44, 0), (-36, 8), (36, 8), (44, 0)), GREEN, 5, -.1, tex=.3); m = f.form(pts((-22, 6), (-22, 58), (-15, 72), (0, 78), (15, 72), (22, 58), (22, 6)), STONE, 8, .04, tex=.15); q = P(0, 50); [f.stroke([(q[0] + math.cos(a) * 14, q[1] + math.sin(a) * r), (q[0] + math.cos(a + .7) * 14, q[1] + math.sin(a + .7) * r)], STONE[1], .7) for r in (6, 12) for a in np.arange(9) * .7]
    f.orb(q[0] + 14 * math.cos(tau * t), q[1] + 6 * math.sin(tau * t), 2.6, 2.6, SOUL, .2); f.orb(*q, 4, 4, IRON, .1); f.stroke(pts((-12, 24), (12, 24)), STONE[1], .7); f.stroke(pts((-9, 18), (9, 18)), STONE[1], .7); [f.orb(*P(x, y), 3, 3, r, .1) for x, y, r in ((-32, 9, RED), (-28, 12, BONE), (30, 9, PURP), (34, 11, RED))]; rect(f, 27, 7, 31, 16, BONE, .8) if False else None
    if k > .1: beam(f, 0, 8, 34, 80, k, SOUL, t)
    aura(f, 0, 40, 40, .5 + k, SOUL, 10, t)
def nest(f, t, k):
    f.form(pts((-30, 6), (-36, 18), (-20, 15), (0, 12), (20, 15), (36, 18), (30, 6), (18, -1), (-18, -1)), ramp('151019', '2d2530', '4a3e48', '736670', 'a89aa0'), 7, .0, tex=.5); [f.stroke(pts((-31 + j * 7, 15), (-25 + j * 7, 5)), (90, 78, 86) if j % 2 else (30, 24, 32), .7) for j in range(9)]
    h = 22 + 34 * k + 3 * S(t); flame(f, 0, 13, h, 9 + 7 * k, t); [flame(f, x, 13, h * .5, 6, t + x * .1) for x in (-12, 12)]
    if k > .4:                                                  # wings of fire
        y = 48 + 3 * S(t)
        for sd in (-1, 1): z = [P(0, y), P(sd * 18, y + 14 + 5 * S(t, .1)), P(sd * 40, y + 20 + 10 * S(t)), P(sd * 30, y + 2), P(sd * 14, y - 6)]; f.glow(np.where(ring(z), .5 + .3 * noise(X * .2, Y * .2 - t * 6, 3), 0), FIRE)
        q = P(0, y + 10); f.glow(np.maximum(0, 1.1 - np.hypot((X - q[0]) / 6, (Y - q[1]) / 8)), FIRE)
    else: q = P(0, 18); f.orb(q[0], q[1], 8 + .6 * S(t), 6.5 + .6 * S(t), ramp('3d0f14', '8f2419', 'd9531e', 'f5973a', 'ffd47a'), .1); [f.flat(np.hypot(X - q[0] - x, (Y - q[1]) * 1.6) < 1.4, FIRE[0]) for x in (-3, 3)]
    aura(f, 0, 40, 38, .7 + k, FIRE, 11, t)
def curtain(f, t, k):
    rect(f, -50, 0, 50, 7, WOOD, .5); o = 14 * k
    f.flat(poly(pts((-44, 7), (44, 7), (44, 84), (-44, 84))), (10, 6, 16)); beam(f, 0, 8, 26, 74, .35 + .6 * k, SUN, t)
    for sd in (-1, 1): f.robe(pts((sd * 46, 88), (sd * 24, 88), (sd * (6 + o), 88)) if sd < 0 else pts((sd * (6 + o), 88), (sd * 24, 88), (sd * 46, 88)), pts((sd * 47, 7), (sd * 38, 6), (sd * (20 + o + 2 * S(t)), 7)) if sd < 0 else pts((sd * (20 + o + 2 * S(t)), 7), (sd * 38, 6), (sd * 47, 7)), RED, 7, .02, seed=sd); f.limb(pts((sd * 46, 34), (sd * (34 + o * .5), 30), (sd * (24 + o), 38)), (1.8, 1.8, 1.8), GOLD, .1)
    for j in range(7): x = -48 + j * 16; f.form(pts((x - 8, 92), (x + 8, 92), (x + 7, 80), (x, 74 + S(t, j * .1)), (x - 7, 80)), RED, 5, .08); f.orb(*P(x, 74 + S(t, j * .1)), 1.6, 1.6, GOLD, .2)
    seg(f, (-52, 93), (52, 93), 2.6, GOLD, .05); aura(f, 0, 40, 30, .5 + k, SUN, 9, t)
def basket(f, t, k):
    y = 26 + 3 * S(t) - 18 * k; f.limb([P(2 * S(t), 110), P(1.4 * S(t, .1), 80), P(0, y + 32)], (1.2, 1.2, 1.2), PAPER, -.1, n=40); [f.limb(pts((0, y + 32), (x, y + 12)), (.8, .8), PAPER, .0, n=14) for x in (-18, 18)]; m = f.form(pts((-21, y + 14), (-17, y - 4), (-8, y - 8), (8, y - 8), (17, y - 4), (21, y + 14)), WOOD, 7, .1); q = (np.floor((X - CX) / 4) + np.floor((Y - P(0, y)[1]) / 4)) % 2 == 0; f.ink(m & q, WOOD, relief(m, 7) - .12, .4); f.orb(*P(0, y + 14), 21.5, 4.4, WOOD, .22); f.flat(((X - CX) / 18) ** 2 + ((Y - P(0, y + 14)[1]) / 2.8) ** 2 < 1, WOOD[0]); f.form(pts((-9, y + 12), (-4, y + 25), (9, y + 23), (8, y + 11)), PAPER, 3, .15, soft=False); [line(f, (-4, y + 21 - j * 3), (5, y + 20 - j * 3), PAPER[1], .5) for j in range(3)]
    if k > .1: coins(f, [(-12 + j * 5, y + 16 + (j % 2) * 2, 1) for j in range(6)])
    aura(f, 0, y + 14, 34, .3 + k, SUN, 8, t)
def boots(f, t, k):
    lea = ramp('150c12', '34202a', '5a3a38', '8a5e4a', 'bc9068'); f.form(pts((-44, 2), (-20, 5), (10, 4), (40, 3), (20, -1), (-30, -1)), BLUE, 3, .0)
    for x, h in ((-10, 2 * max(0, S(t, 0, 2)) * (t < .5) + 5 * k * abs(S(t))), (15, 2 * max(0, S(t, .5, 2)) * (t > .5) + 5 * k * abs(S(t, .25)))): f.form(pts((x - 7, 34 + h), (x + 9, 34 + h), (x + 8, 14 + h), (x + 9, 2 + h), (x - 18, 2 + h), (x - 19, 8 + h), (x - 8, 13 + h)), lea, 7, .06); rect(f, x - 8, 30 + h, x + 10, 36 + h, lea, .75); f.stroke(pts((x - 18, 3 + h), (x + 9, 3 + h)), lea[0], 1.); f.form(pts((x - 5, 36 + h), (x - 3, 44 + h), (x + 6, 43 + h), (x + 7, 36 + h)), BONE, 3, .1); [f.stroke(pts((x - 7, 20 + j * 4 + h), (x - 1, 21 + j * 4 + h)), PAPER[2], .5) for j in range(3)]
    if k > .1: coins(f, [(-34 + j * 7, 3 + (j % 2) * 2, 1) for j in range(4)])
    aura(f, 0, 24, 34, .3 + k, SUN, 7, t)
def hive(f, t, k):
    seg(f, (-20, 104), (0, 92), 2.4, WOOD); vd = ramp('0a0714', '1c1230', '35204e', '5a3a78', '8a68a8')
    for j, (y, w) in enumerate(((22, 12), (32, 20), (43, 25), (55, 26), (67, 22), (78, 15), (87, 8))): f.orb(*P(1.2 * S(t, j * .03), y), w, 7.6, vd, .06)
    f.flat(np.hypot(X - P(2, 36)[0], Y - P(0, 36)[1]) < 6, (6, 4, 12)); z = P(2, 36); f.glow(np.maximum(0, (.5 + .4 * k) * (1 - np.hypot(X - z[0], Y - z[1]) / 6)), ARCANE)
    for j in range(6): a = tau * (t + j / 6); x, y = (34 + 6 * S(j * .3)) * math.cos(a), 50 + 26 * math.sin(a * (2 if j % 2 else 1) + j); q = P(x, y); f.orb(q[0], q[1], 2.6, 2, GOLD if j % 2 else ARCANE, .1); f.glow(np.where(np.hypot((X - q[0]) / 2, (Y - q[1] + 3) / 1.6) < 1, .5, 0), SOUL)
    f.limb([P(4, 16), P(5, 12 - 4 * t)], (1.6, 2.2), ARCANE, -.2, n=8); aura(f, 0, 50, 44, .4 + k, ARCANE, 10, t)
def beacon(f, t, k):
    f.form(pts((-24, 0), (-16, 58), (16, 58), (24, 0)), BONE, 10, .0, soft=False); [f.form(pts((-23 + j * 4.2, 4 + j * 26), (23 - j * 4.2, 4 + j * 26), (21 - j * 4.2, 16 + j * 26), (-21 + j * 4.2, 16 + j * 26)), RED, 8, .0, soft=False) for j in (0, 1)]; rect(f, -21, 57, 21, 62, IRON, .6); g = poly(pts((-13, 62), (13, 62), (13, 82), (-13, 82))); f.flat(g, (30, 20, 20)); a = math.cos(tau * t); q = P(0, 72); d = np.hypot(X - q[0], Y - q[1]); f.glow(np.where(g, 1 - d / 22, 0), SUN)
    [rect(f, x - 1, 62, x + 1, 82, IRON, .5) for x in (-13, -4, 5, 13)]; f.form(pts((-18, 82), (0, 98), (18, 82)), RED, 6, .05, soft=False); f.orb(*P(0, 98), 2.2, 2.2, GOLD, .1); u = (X - q[0]) * (1 if a > 0 else -1) / 64; air(f, np.where((u > .1) & (np.abs(Y - q[1]) < 3 + 17 * u), abs(a) * (.75 + .25 * k) * np.clip(1.1 - u, 0, 1), 0), SUN); rect(f, -5, 0, 5, 14, WOOD, .3)
def mask(f, t, k):
    f.form(pts((-30, 6), (-30, 92), (30, 92), (30, 6)), PURP, 5, -.15, soft=False); seg(f, (-32, 92), (32, 92), 2.2, GOLD, .05)
    def face(x, y, r, mood, b):
        f.form(pts((x - 13, y + 11), (x - 14, y), (x - 8, y - 12), (x, y - 16), (x + 8, y - 12), (x + 14, y), (x + 13, y + 11), (x, y + 14)), r, 8, .12); [f.flat(((X - P(x + e, 0)[0]) / 4) ** 2 + ((Y - P(0, y + 3)[1]) / (2.2 + b)) ** 2 < 1, (14, 8, 20)) for e in (-6, 6)]; f.stroke(pts((x - 6, y - 7 + 2.4 * mood), (x, y - 7 - 1.6 * mood), (x + 6, y - 7 + 2.4 * mood)), (14, 8, 20), 1.1); [f.glow(np.where(np.hypot(X - P(x + e, 0)[0], Y - P(0, y + 3)[1]) < 1.2, .5 + .5 * k, 0), ARCANE) for e in (-6, 6)]
    b = 2 * S(t); face(-14, 70 + b, BONE, 1, 0); face(14, 48 + 2 * S(t, .33), GOLD, -1, .4); face(-10, 27 + 2 * S(t, .66), RED, 1.4 * k, .2); aura(f, 0, 50, 40, .5 + k, ARCANE, 10, t)
def shrine(f, t, k):
    rect(f, -28, 0, 28, 8, STONE, .5); f.form(pts((-24, 8), (-24, 60), (0, 82), (24, 60), (24, 8)), WOOD, 7, .0, soft=False); f.form(pts((-32, 56), (0, 88), (32, 56), (28, 53), (0, 80), (-28, 53)), WOOD, 4, .1, soft=False); g = ring(pts((-14, 12), (-14, 44), (0, 56), (14, 44), (14, 12))); f.flat(g, (18, 9, 16)); f.orb(*P(0, 34), 5, 6, GOLD, .1); f.robe(pts((-6, 29), (0, 30), (6, 29)), pts((-9, 13), (0, 12), (9, 13)), GOLD, 4, .0)
    for j in range(16): x = (-21, 21, -18, 18)[j % 4] + 2 * S(j * .23); y = 12 + (j // 4) * 11 + (j % 3) * 3; f.orb(*P(x, y), 1.3, 1.3, IRON, .3)
    for x in (-24, -14, 14, 24): h = 7 + abs(x) % 5; rect(f, x - 1.8, 8, x + 1.8, 8 + h, BONE, .8); flame(f, x, 8 + h, 8 + S(t, x * .07), 2.2, t + x * .1)
    z = P(0, 36); f.glow(np.where(g & ~(np.hypot((X - z[0]) / 10, (Y - z[1]) / 22) > 1) & CHECK, .3 + .5 * k, 0), SUN); rays(f, 0, 40, 50, .3 + .8 * k, SUN, t); aura(f, 0, 50, 36, .3 + k, SUN, 8, t)
def cups(f, t, k):
    [rect(f, x - 2.4, 0, x + 2.4, 24, WOOD, .35) for x in (-30, 30)]; rect(f, -40, 24, 40, 30, WOOD, .65); f.robe(pts((-36, 30), (0, 30), (36, 30)), pts((-34, 20), (-12, 18), (12, 18), (34, 20)), GREEN, 6, .0); clay = ramp('2e1218', '6c2c24', 'a85636', 'd88c58', 'f8c898')
    for j in range(3): a = tau * t * (1 - k) + j * tau / 3; x = 22 * math.cos(a) if k < .5 else (-22, 0, 22)[j]; z = 2 * math.sin(a) * (1 - k); up = 16 * max(0, k - .2) if j == 1 else 0; f.form(pts((x - 8, 31 + z + up), (x - 5.6, 46 + z + up), (x + 5.6, 46 + z + up), (x + 8, 31 + z + up)), clay, 6, .06, soft=False); f.stroke(pts((x - 7, 36 + z + up), (x + 7, 36 + z + up)), clay[1], .7)
    if k > .3: f.orb(*P(0, 33), 3, 1.8, GOLD, .2); coins(f, [(j * 5, 32, 1) for j in (-1, 1)]); beam(f, 0, 32, 9, 40, k, SUN, t)
    aura(f, 0, 44, 34, .3 + k, SUN, 7, t)
def sign(f, t, k):
    a = 1.1 * k; rect(f, -40, 0, -32, 46, WOOD, .5); f.orb(*P(-36, 48), 4.4, 4.4, RED, .15); c, s = math.cos(a), math.sin(a); Q = lambda u, v: P(-36 + u * c - v * s, 34 + u * s + v * c)
    for j in range(7): f.form([Q(j * 11, -4), Q(j * 11 + 11, -4), Q(j * 11 + 11, 4), Q(j * 11, 4)], RED if j % 2 else BONE, 3, .1, soft=False)
    f.form([Q(-12, -6), Q(-4, -6), Q(-4, 6), Q(-12, 6)], IRON, 3, .1); rect(f, 36, 0, 42, 32, WOOD, .45); rect(f, -14, 0, -10, 40, WOOD, .4) if k < .3 else None; f.form(pts((-28, 66 + S(t)), (28, 68 + S(t)), (28, 50 + S(t)), (-28, 48 + S(t))), WOOD, 4, .1, soft=False); [line(f, (-22 + j * 12, 60 + S(t)), (-14 + j * 12, 60 + S(t)), PAPER[3], 1.) for j in range(4)]; line(f, (-20, 54 + S(t)), (16, 55 + S(t)), PAPER[2], .7); [f.limb(pts((x, 67 + S(t)), (x, 108)), (.8, .8), IRON, .1, n=30) for x in (-22, 22)]; aura(f, 0, 58, 40, .2 + k, SUN, 7, t)
def cart(f, t, k):
    f.form(pts((-44, 22), (-40, 40), (40, 40), (44, 22), (36, 16), (-36, 16)), WOOD, 6, .04, soft=False); [seg(f, (x, 17), (x, 39), .5, WOOD, -.4) for x in (-24, -8, 8, 24)]; f.form(pts((-38, 40), (-36, 66), (-22, 80), (0, 84), (22, 80), (36, 66), (38, 40)), BONE, 12, .0); [f.stroke(pts((x, 41), (x * .95, 64), (x * .6, 81)), BONE[1], .7) for x in (-24, 0, 24)]; g = ring(pts((-13, 41), (-14, 56), (0, 66), (14, 56), (13, 41))); f.flat(g, (20, 12, 22))
    f.glow(np.where(g, (.3 + .5 * k + .08 * S(t, 0, 2)) * np.clip(1 - np.hypot((X - P(0, 0)[0]) / 15, (Y - P(0, 46)[1]) / 18), 0, 1) * 1.3, 0), FIRE)
    for x in (-26, 26): q = P(x, 12); d = np.hypot(X - q[0], Y - q[1]); f.part((d < 13) & (d > 9.4), WOOD, .55); [f.limb([q, (q[0] + math.cos(a) * 10, q[1] + math.sin(a) * 10)], (1.1, 1.1), WOOD, .1, n=8) for a in np.arange(6) * tau / 6]; f.orb(*q, 3, 3, IRON, .1)
    if k > .2: pile(f, 0, 12, 6 * k, 9); beam(f, 0, 50, 12, 46, k, SUN, t)
    aura(f, 0, 60, 44, .2 + k, FROST, 9, t)
def moonlets(f, t, k):
    f.form(pts((-52, 0), (-30, 6), (0, 8), (30, 6), (52, 0)), GREEN, 5, -.05, tex=.3); mo = ramp('2a2c50', '5a62a0', '9aa8d8', 'd4e0f8', 'ffffff')
    for j, (x, r, y) in enumerate(((-34, 9, 16), (-12, 12, 22), (14, 8, 15), (34, 11, 20), (4, 7, 46), (-26, 6, 50))): b = 3 * abs(S(t, j * .17)) * (1 + k); q = P(x, y + b); f.orb(q[0], q[1], r, r, mo, .1); [f.flat(np.hypot(X - q[0] - u * r, Y - q[1] - v * r) < r * .2, mo[2]) for u, v in ((.3, .35), (-.4, .3), (.1, -.4))]; [f.flat(np.hypot(X - q[0] + r * .25 + e, Y - q[1]) < .9, (20, 20, 44)) for e in (-r * .2, r * .3)]; air(f, np.clip(1 - np.hypot(X - q[0], Y - q[1]) / (r * 2.2), 0, 1) * (.5 + .3 * k), FROST)
    aura(f, 0, 40, 46, .6 + k, FROST, 12, t)
def chair(f, t, k):                                            # the bottom of everything: a kitchen chair, one of its legs on a folded paper
    beam(f, 0, 26, 24, 84, .25 + .6 * k, SUN, t); f.orb(*P(2, 1), 27, 4.4, STONE, -.1); r = .025 * S(t) * (1 - k); Q = lambda x, y: P(x + y * r, y)
    for x, y in ((-10, 58), (15, 58)): f.limb([Q(x, 10), Q(x + 1, 34), Q(x + 2, y + 6)], (2.5, 2.5, 2.2), WOOD, -.08, n=30)
    for y, w in ((59, 2.7), (49, 2.), (41, 2.)): f.limb([Q(-11, y), Q(3, y + 2.4), Q(18, y)], (w,) * 3, WOOD, .06, n=24)
    f.form([Q(-21, 27), Q(-11, 34), Q(20, 34), Q(17, 27)], WOOD, 3, .2, soft=False); f.form([Q(-21, 27), Q(17, 27), Q(17, 23), Q(-21, 23)], WOOD, 2, -.05, soft=False)
    for x in (-19, 14): f.limb([Q(x, 25), Q(x + .5, 12), Q(x, 1.5)], (2.7, 2.5, 2.1), WOOD, .05, n=24)
    f.limb([Q(-18, 11), Q(14, 11)], (1.4, 1.4), WOOD, 0, n=20); f.form(pts((-25, 0), (-24, 3.4), (-13, 4), (-12, .4)), PAPER, 2, .1, soft=False); line(f, (-23, 2), (-14, 2.4), PAPER[1], .5); aura(f, 0, 44, 32, .35 + .7 * k, SUN, 8, t)
def shell(f, t, k):
    sand = ramp('3a2418', '7a5434', 'b88a54', 'e4c088', 'fbe8bc'); pink = ramp('3a1024', '7c2a44', 'c45a68', 'f09a8c', 'ffd8bc', 'fff6ea'); f.form(pts((-40, 0), (-26, 6), (0, 8), (28, 5), (42, 0)), sand, 5, .0, tex=.4); c = P(0, 34); R = 27
    m = f.form(pts((-30, 26), (-27, 48), (-9, 62), (13, 60), (28, 45), (29, 24), (14, 8), (-8, 6), (-27, 10)), pink, 15, .03); d = np.hypot(X - c[0], (Y - c[1]) * 1.02); a = np.arctan2(Y - c[1], X - c[0]); sp = (np.log(np.maximum(d, .7)) * 2.05 - a / tau * 1.45 + t * (.0 + k)) % 1
    f.rgb[m & (sp < .16)] = pink[0]; f.rgb[m & (sp >= .16) & (sp < .34) & CHECK] = pink[1]; f.rgb[m & (sp > .8) & (np.abs(np.sin(a * 9 + d * .3)) > .8)] = pink[5]
    f.form(pts((-30, 26), (-40, 20), (-36, 8), (-22, 4), (-8, 6), (-18, 14)), pink, 5, .12); q = P(-28, 13); h = ((X - q[0]) / 8) ** 2 + ((Y - q[1]) / 5) ** 2 < 1; f.flat(h, pink[0]); f.glow(np.where(h, .35 + .15 * S(t) + .6 * k, 0), ARCANE)
    for j in range(3): z = (t + j / 3) % 1; r = 14 + 44 * z; g = np.hypot(X - q[0], (Y - q[1]) * 1.3); air(f, np.where((np.abs(g - r) < 2.) & (X < q[0] + 4), (.25 + .6 * k) * (1 - z), 0), ARCANE)
    aura(f, 0, 38, 36, .3 + k, ARCANE, 8, t)
def umbrella(f, t, k):
    f.form(pts((-19, 0), (-22, 34), (-14, 37), (14, 37), (22, 34), (19, 0)), BLUE, 9, -.02); [rect(f, -21, y, 21, y + 3, GOLD, .55) for y in (4, 28)]; f.orb(*P(0, 36), 18, 3.6, BLUE, -.6); o = k; r = .05 * S(t) * (1 - k); Q = lambda x, y: P(x + y * r, y)
    f.limb([Q(2, 30), Q(3, 60), Q(4, 66 + 22 * o)], (1.7, 1.7, 1.5), WOOD, .1, n=30)
    if o < .3: w = 6; f.form([Q(-3, 38), Q(-w, 58), Q(-3, 84), Q(4, 95) + (1,), Q(10, 84), Q(13, 58), Q(9, 38)], RED, 5, .05); [f.form([Q(x, y), Q(x + 6, y + 2), Q(x + 5, y + 10), Q(x - 1, y + 9)], c, 2, .1) for x, y, c in ((-4, 52, GREEN), (4, 66, GOLD), (-1, 78, PURP))]; f.limb([Q(-4, 50), Q(4, 47), Q(12, 50)], (1.4,) * 3, PAPER, .1, n=14)
    else:
        w, y = 14 + 32 * o, 62 + 10 * o; cols = (RED, GOLD, GREEN, PURP, RED, BLUE)
        for j in range(6): a, b = -1 + j / 3, -1 + (j + 1) / 3; f.form([Q(4, y + 24), Q(4 + a * w * .8, y + 14 * (1 - a * a * .5)), Q(4 + a * w, y - 2), Q(4 + (a + b) / 2 * w, y + 4), Q(4 + b * w, y - 2), Q(4 + b * w * .8, y + 14 * (1 - b * b * .5))], cols[j], 4, .1 - .06 * j, soft=False)
        f.orb(*Q(4, y + 26), 2, 2, GOLD, .2)
    for j in range(14): u = (t + j * .37) % 1; x, y = -50 + (j * 29) % 104, 100 * (1 - u) + 4; (f.stroke([P(x, y), P(x - 1, y + 5)], GLASS[3], .5, np.ones((H, W), bool)) if not (k > .3 and abs(x - 4) < 44 and y < 70) else None)
    aura(f, 0, 60, 34, .2 + k, SUN, 7, t)
def feather(f, t, k):
    f.form(pts((-24, 0), (-18, 6), (18, 6), (24, 0)), IRON, 4, 0); seg(f, (0, 5), (0, 20), 2.4, IRON); y = 40 + 9 * S(t) + 30 * k; a = .5 + .22 * S(t, .25) - .3 * k; c, s_ = math.cos(a), math.sin(a); Q = lambda u, v: P(u * c - v * s_, y + u * s_ + v * c)
    vane = [Q(-30, -1), Q(-20, 8), Q(0, 12), Q(22, 9), Q(38, 3) + (1,), Q(24, -5), Q(2, -10), Q(-18, -7)]; m = f.form(vane, BLUE[1:] + [BONE[4]], 7, .22); f.limb([Q(-44, -5), Q(-10, 0), Q(36, 3)], (1.3, 1.1, .5), PAPER, .1, n=40)
    for j in range(9): u = -20 + j * 6.4; f.stroke([Q(u, .5), Q(u - 6, 9)], BLUE[3], .4, m); f.stroke([Q(u, -.5), Q(u - 6, -8)], BLUE[2], .4, m)
    f.orb(*P(0, 20), 15, 3.4, IRON, .1)
    for j in range(4): u = (t + j / 4) % 1; x = -24 + j * 16; q = P(x, 12 + 78 * u); f.glow(np.where((np.abs(X - q[0]) + (Y - q[1]) < 4) & (Y > q[1] - .5) & (np.abs(X - q[0]) > (Y - q[1] - 0)) & (Y - q[1] < 3) & ~f.solid, .7 * math.sin(math.pi * u), 0), SOUL)
    beam(f, 0, 18, 20, 84, .3 + .6 * k, SOUL, t); aura(f, 0, 56, 32, .4 + k, SOUL, 8, t)
def boat(f, t, k):
    b = 2 * S(t); x0 = 14 * k; r = .07 * S(t, .2); Q = lambda x, y: P(x0 + x - y * r, 13 + b + y + x * r); w = lambda x: 9 + 2.2 * math.sin(x * .16 + tau * t)
    f.form(pts((-52, 0), *[(x, w(x) + 3) for x in range(-52, 53, 8)], (52, 0)), BLUE, 6, -.12)
    f.limb([Q(0, 14), Q(0, 52)], (1.2, .9), WOOD, .1, n=20); f.form([Q(2, 18), Q(2, 52), Q(24, 20)], PAPER, 4, .05, soft=False); f.form([Q(-2, 18), Q(-2, 46), Q(-16, 20)], PAPER, 4, .14, soft=False); [f.stroke([Q(6, 38 - j * 5), Q(11 + j * 3, 37 - j * 5)], PAPER[0], .5) for j in range(4)]
    f.form([Q(-32, 16), Q(-20, -3), Q(20, -3), Q(32, 16), Q(8, 9), Q(0, 17), Q(-8, 9)], PAPER, 5, .06, soft=False); f.stroke([Q(-18, -2), Q(0, 16), Q(18, -2)], PAPER[1], .6); f.orb(*Q(-24, 9), 4, 4, RED, .1); [f.flat(np.hypot(X - Q(-24 + i, 9 + j)[0], Y - Q(-24 + i, 9 + j)[1]) < .7, RED[0]) for i in (-1.3, 1.3) for j in (-1.3, 1.3)]
    z = Q(26, 18); f.glow(np.hypot(X - z[0], Y - z[1]) < 2.2, FIRE); d = np.hypot(X - z[0], Y - z[1]); air(f, np.clip(1 - d / 26, 0, 1) ** 1.5 * (.4 + .4 * k), FIRE)
    f.form(pts((-52, 0), *[(x, w(x + 9) - 1) for x in range(-52, 53, 8)], (52, 0)), BLUE, 6, .10); [f.stroke([P(x, w(x + 9) - 1.5), P(x + 7, w(x + 16) - 1.5)], BLUE[4], .5) for x in range(-48, 44, 16)]; aura(f, 0, 34, 36, .3 + k, SOUL, 7, t)
def milk(f, t, k):                                             # what they leave out for whoever comes
    f.form(pts((-40, 24), (-34, 30), (34, 30), (40, 24)), WOOD, 3, .12, soft=False); rect(f, -40, 20, 40, 25, WOOD, .5); [f.limb(pts((x, 21), (x * 1.06, 1)), (3, 2.4), WOOD, 0, n=14) for x in (-32, 32)]
    f.form(pts((-4, 28), (-3, 54), (15, 54), (16, 28), (6, 26)), GLASS, 5, .08, soft=False); l = 48 - 16 * k; f.form(pts((-2, 29), (-1.4, l), (13.4, l), (14, 29)), BONE[2:] + [(255, 255, 255)], 5, .16, soft=False); f.orb(*P(6, l), 7.4, 2, BONE[3:] + [(255, 255, 255)], .3); f.stroke(pts((0, 32), (.6, 51)), GLASS[4], .7)
    f.orb(*P(-24, 28), 9, 3, BONE, .1); f.form(pts((-28, 28), (-28, 41), (-20, 41), (-20, 28)), PAPER, 3, .1, soft=False); flame(f, -24, 41, 13, 7, t); z = P(-24, 46); d = np.hypot(X - z[0], Y - z[1]); air(f, np.clip(1 - d / 46, 0, 1) ** 1.6 * (.6 + .3 * k), FIRE)
    f.form(pts((18, 29), (22, 33), (36, 33), (34, 29)), PAPER, 2, .15, soft=False); line(f, (23, 31.6), (32, 31.6), PAPER[0], .4); aura(f, 4, 52, 28, .25 + k, SUN, 7, t)
def bone(f, t, k):
    f.form(pts((-44, 0), (-36, 10), (-14, 16), (12, 15), (36, 9), (44, 0)), ramp('140c10', '2e1e1c', '523a2c', '7c5c40', 'a4825c'), 8, .0, tex=.5); y = 14 + 20 * k + 1.5 * S(t) * k; a = .85 - .85 * k; c, s_ = math.cos(a), math.sin(a); Q = lambda u, v: P(u * c - v * s_, y + 24 * (1 - k) + 6 + u * s_ + v * c)
    f.limb([Q(-26, 0), Q(0, 1.5), Q(26, 0)], (4.6, 3.8, 4.6), BONE, .08, n=30); [f.orb(*Q(u, v), 6, 5.6, BONE, .1) for u, v in ((-29, 5), (-30, -4), (29, 5), (30, -4))]; f.stroke([Q(6, 4), Q(10, 0), Q(14, 3)], BONE[1], .8)
    if k < .5: f.form(pts((-26, 10), (-12, 19), (4, 17), (0, 8), (-14, 6)), ramp('140c10', '2e1e1c', '523a2c', '7c5c40', 'a4825c'), 4, .05, tex=.5)
    z = P(0, 44); d = np.hypot(X - z[0], Y - z[1]); q = np.abs(d - 34 - 2 * S(t)) < 1.; f.glow(np.where(q & ((np.arctan2(Y - z[1], X - z[0]) * 6 / math.pi + 12 * t) % 1 < .5) & ~f.solid, .35 + .5 * k, 0), SOUL); aura(f, 0, 44, 34, .3 + k, SOUL, 8, t)
def frame(f, t, k):
    rect(f, -31, 14, 31, 96, GOLD, .55); f.form(pts((-34, 12), (-34, 98), (34, 98), (34, 12)), GOLD, 5, .02, soft=False); f.form(pts((-25, 21), (-25, 89), (25, 89), (25, 21)), GOLD, 3, -.3, soft=False); i = poly(pts((-23, 23), (-23, 87), (23, 87), (23, 23))); f.flat(i, (14, 10, 26)); f.ink(i & (BAYER < .5), PURP, .25 + .12 * np.sin(Y * .08 + tau * t))
    for x, y in ((-34, 98), (34, 98), (-34, 12), (34, 12)): f.orb(*P(x, y), 5.4, 5.4, GOLD, .12); f.orb(*P(x, y), 2, 2, RED, .15)
    f.form(pts((-10, 98), (-6, 106), (0, 109), (6, 106), (10, 98)), GOLD, 4, .1); rect(f, -11, 8, 11, 13, GOLD, .8); line(f, (-7, 10.5), (7, 10.5), GOLD[0], .5); f.limb(pts((-14, 10), (-24, 0)), (2.4, 2), WOOD, 0, n=12); f.limb(pts((14, 10), (24, 0)), (2.4, 2), WOOD, 0, n=12)
    if k > .05:                                                 # somebody who was not in it
        h = k; f.form([P(-15, 23), P(-13, 23 + 24 * h), P(-5, 23 + 30 * h), P(5, 23 + 30 * h), P(13, 23 + 24 * h), P(15, 23)], PURP, 6, .0, cut=i); m, _, _ = f.orb(*P(0, 23 + 40 * h), 9, 10 * h, PURP, .08); [f.glow(np.where(((X - P(x, 0)[0]) / 1.6) ** 2 + ((Y - P(0, 24 + 40 * h)[1]) / 2) ** 2 < 1, .9 * k, 0), SOUL) for x in (-3.4, 3.4)]
    u = (t * 1.6) % 1.6 - .3; f.glow(np.where(i & (np.abs((X - CX) / 50 + (Y - GROUND + 55) / 110 - u + .5) < .03) & ~((f.rgb == np.array(PURP[4])).all(-1)), .35, 0), ARCANE); aura(f, 0, 56, 44, .3 + k, ARCANE, 9, t)
def button(f, t, k):
    f.form(pts((-24, 0), (-28, 6), (28, 6), (24, 0)), IRON, 4, .0); f.form(pts((-24, 6), (-24, 92), (24, 92), (24, 6)), IRON, 5, .05, soft=False); rect(f, -19, 12, 19, 86, IRON, .3, 0, .1); [f.orb(*P(x, y), 1.7, 1.7, IRON, .3) for x in (-21, 21) for y in (10, 88)]
    for r in range(4):
        for c in range(3): x, y = -12 + c * 12, 52 + r * 9; f.orb(*P(x, y), 3.4, 3.4, BONE, -.12 - .04 * ((r * 3 + c) % 3)); f.flat(np.hypot(X - P(x, y)[0], Y - P(x, y)[1]) < 1., BONE[0])
    pr = 1.6 * max(0, math.sin(math.pi * k)); f.orb(*P(0, 30), 13, 13, GOLD, .02); f.orb(*P(0, 30 - pr * .4), 10 - pr, 10 - pr, RED, .14); q = P(-3, 34); f.flat(np.hypot((X - q[0]) / 1.5, Y - q[1]) < 1.8, RED[4]); z = P(0, 30); d = np.hypot(X - z[0], Y - z[1]); air(f, np.clip(1 - d / (30 + 20 * k), 0, 1) ** 1.3 * (.35 + .2 * S(t) + .4 * k), RED); aura(f, 0, 36, 32, .2 + k, SUN, 8, t)
def chess(f, t, k):
    f.form(pts((-42, 22), (-32, 34), (32, 34), (42, 22)), WOOD, 3, .05, soft=False); rect(f, -42, 16, 42, 22, WOOD, .5); [f.limb(pts((x, 17), (x * 1.05, 0)), (3.4, 2.6), WOOD, -.05, n=12) for x in (-34, 34)]
    for r in range(3):
        for c in range(6):
            if (r + c) % 2: a, b = 23 + r * 3.5, 23 + (r + 1) * 3.5; g = lambda y: 38 - (y - 22) * .75; x0, x1 = -1 + c / 3, -1 + (c + 1) / 3; f.flat(poly(pts((x0 * g(a), a), (x0 * g(b), b), (x1 * g(b), b), (x1 * g(a), a))), BONE[3])
    def man(x, y, h, r, lo=0.): f.orb(*P(x, y + 1), 5.6, 2.2, r, lo); f.form(pts((x - 4, y + 2), (x - 1.8, y + h * .6), (x + 1.8, y + h * .6), (x + 4, y + 2)), r, 3, lo + .05); f.orb(*P(x, y + h * .78), 3.4, 3.4, r, lo + .12)
    for x, y, h, r in ((-22, 30, 15, PURP), (18, 31, 14, PURP), (26, 26, 17, PURP)): man(x, y, h, r)
    x, y = -10 + 20 * k, 26 + 7 * k + 5 * abs(S(t)) * (1 - k); man(x, y, 21, BONE, .1)
    if k > .4: q = P(x, y + 22); f.form([(q[0] - 5, q[1] + 1), (q[0] - 6, q[1] - 7), (q[0] - 2.6, q[1] - 3), (q[0], q[1] - 9), (q[0] + 2.6, q[1] - 3), (q[0] + 6, q[1] - 7), (q[0] + 5, q[1] + 1)], GOLD, 2, .2, soft=False); beam(f, x, 34, 12, 60, k, SUN, t)
    aura(f, 0, 50, 36, .25 + k, SUN, 8, t)
PROPS = {n: globals()[{'coins': 'coinsprop'}.get(n, n)] for n in 'chest well altar mirror door bell urns table fire statue lantern egg cage clock organ pool stall books coins crown violin compass sun mountain scales cauldron letter key stairs tomb nest curtain basket boots hive beacon mask shrine cups sign cart moonlets chair shell umbrella feather boat milk bone frame button chess'.split()}

def draw(name):
    F = []
    for row in range(3):
        for i in range(N):
            if row == 1 and i >= ACT: break
            f = Fig(); k = (0., (i + 1) / (ACT + 1), 1.)[row]; k = k * k * (3 - 2 * k); PROPS[name](f, i / N, k); F.append((row, i, *finish(f), getattr(f, 'soft', None)))
    return F
def halo(light, soft=None):
    from PIL import ImageFilter
    c = light[..., :3].astype(np.float32) / 255; top = c.max(-1, keepdims=True); e = c * np.clip((top - .2) / .65, 0, 1) * (light[..., 3:] > 0) * .6; im = Image.fromarray((e * 255).astype(np.uint8)); near = np.asarray(im.filter(ImageFilter.GaussianBlur(1.4)), np.float32); far = np.asarray(im.filter(ImageFilter.GaussianBlur(5.)), np.float32)
    v = near * .8 + far * .9; v = np.clip(v + soft * .8 if soft is not None else v, 0, 255); return (v.reshape(H // 2, 2, W // 2, 2, 3).mean((1, 3)) + .5).astype(np.uint8)
def meta(path):
    if os.path.exists(path + '.meta'): return
    L = open(os.path.join(OUT, '..', 'Enemies', 'salamander_sheet.png.meta'), encoding='utf-8').read().split('\n'); L[1] = 'guid: ' + hashlib.md5(('sprite-events/' + os.path.basename(path)).encode()).hexdigest(); open(path + '.meta', 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
def build(name):
    os.makedirs(OUT, exist_ok=True); sheet = np.zeros((H * 3, W * N, 4), np.uint8); glow = np.zeros((H * 3 // 2, W * N // 2, 4), np.uint8); glow[..., 3] = 255
    for row, i, a, b, c in draw(name): cell = lay(a, b); sheet[row * H:(row + 1) * H, i * W:(i + 1) * W] = cell; glow[row * H // 2:(row + 1) * H // 2, i * W // 2:(i + 1) * W // 2, :3] = halo(b, c)
    for file, d in ((name, sheet), (name + '_halo', glow)): p = os.path.join(OUT, file + '.png'); Image.fromarray(d).save(p); meta(p)
    return name
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--') and not a.endswith('.png')]; names = args or list(PROPS)
    if '--preview' in sys.argv:
        S_ = Image.new('RGBA', (W * 8, H * -(-len(names) // 4)), (40, 36, 58, 255))
        for i, n in enumerate(names):
            for j, k in enumerate((0., 1.)): f = Fig(); PROPS[n](f, .2, k); a, b = finish(f); im = Image.fromarray(lay(a, b)); at = ((i % 4 * 2 + j) * W, i // 4 * H); S_.alpha_composite(im, at); g = np.asarray(Image.fromarray(halo(b, getattr(f, 'soft', None))).resize((W, H), 2), np.float32); z = np.asarray(S_.crop((*at, at[0] + W, at[1] + H)), np.float32).copy(); z[..., :3] = np.clip(z[..., :3] + g * .6, 0, 255); S_.paste(Image.fromarray(z.astype(np.uint8)), at)
        S_.save(sys.argv[-1])
    else:
        from multiprocessing import Pool
        with Pool(2) as p: [print(n, flush=True) for n in p.imap(build, names)]
