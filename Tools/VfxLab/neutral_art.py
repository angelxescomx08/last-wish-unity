"""Animated pixel-art illustrations for the neutral cards, the ones any hero can find (88x64, 24 frames at 12 fps,
seamless loop). Same technique and vocabulary as the heroes' loot (docs/art-style.md): no figure, each picture is the
action, drawn as one object computed whole on every frame; damage lands on an enemy's crimson sigil, block is the blue
diamond ward, a draw is a card flipping up.
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, frac, vignette, star4, motes, outline_mask, crescent
from mage_art import sparks, ellipse_ring
from warrior_art import shake, dust_puffs, falling_sparks, rising_chevrons, heater_labels
from rogue_pool_art import speed_lines, converge, diamond_ring
from rogue_pool_art_2 import paint_card, arena, battlefield
from rogue_pool_art_3 import rising_card, discard_pile, card_table, misty_clearing, dojo, lantern_alley, ruined_temple, KB, LB
from rogue_pool_art_4 import comet, moor, paint_boot, BOOT_S
from rogue_pool_art_5 import power_ring
from warrior_pool_art import foe_sigil, armory, dusk_field, arrow_w
from warrior_pool_art_2 import arena_night, forge_night, rampart_night, sound_rings
from mage_pool_art import KG, LG, lerp, ward_rings, smoke
from mage_pool_art_4 import strike_ring

STEEL_SPARKS = (K['white'], K['steel3'], K['steel1'])
FORGE_SPARKS = (KG['spoil3'], KG['spoil2'], KG['spoil1'])
CRIM_SPARKS = (KG['crim5'], KG['crim3'], KG['crim1'])
BLUE = (KB['b1'], KB['b2'], KB['b3'])
SKIN = (hexc('#4a2a26'), hexc('#8a5440'), hexc('#b8775a'), hexc('#e0a27e'))


def hit_of(f, hits):
    """Frames since the latest of `hits` (for foe_sigil), -99 before the first."""
    past = [h for h in hits if h <= f]
    return f - past[-1] if past else -99


def fan_out(c, g, f, born, x0, y0, targets, life=6, step=1):
    """Cards spun out of (x0, y0) to `targets` one after another (`step` frames apart); each sparkles as it arrives
    and fades."""
    for i, (tx, ty) in enumerate(targets):
        a = f - born - i * step
        if not 0 <= a <= life + 1:
            continue
        u = ease_out(min(1.0, (a + 1) / life))
        x, y = lerp(x0, tx, u), lerp(y0, ty, u) - math.sin(u * math.pi) * 4
        fade = 1.0 if a < life else 0.5
        paint_card(c, g, x, y, abs(math.cos(a * 0.9)) if a < life - 1 else 1.0, alpha=fade, glow=0.5)
        if a == life - 1:
            star4(c, g, x, y - 7, 3, col=K['violet3'], edge=K['violet2'], light=L['violet'])


# ---------------------------------------------------------------------------------------- Parada
PA_BUCKLER = (31.0, 32.0)
PA_HIT = 8


def buckler(c, g, x, y, r=8.0, squash=0.8, glint=None, flash=0.0):
    """A small round steel buckler turned a little to the side: a bevelled rim, a ring of rivets, a domed boss."""
    dx, dy = (c.x - x) / squash, c.y - y
    d = np.hypot(dx, dy)
    m = d <= r
    face = m & (d <= r - 1.6)
    c.put(outline_mask(m), K['ink'])
    c.put(m, K['steel1'])
    c.put(face & (dx + dy < r * 0.3), K['steel2'])
    c.put(face & (dx + dy < -r * 0.5), K['steel3'], 0.6)
    c.put(m & ~face & (dx + dy < 0), K['steel3'])
    c.put(m & ~face & (dx + dy > r * 0.6), K['steel0'])
    for i in range(8):
        a = i / 8 * 2 * math.pi + 0.4
        lit = math.cos(a) + math.sin(a) < 0
        c.put(c.pixel(x + math.cos(a) * (r - 3) * squash, y + math.sin(a) * (r - 3)), K['steel4'] if lit else K['steel0'])
    boss = d <= 2.8
    c.put(outline_mask(boss) & face, K['steel0'])
    c.put(boss, K['steel2'])
    c.put(boss & (dx + dy < -0.5), K['steel3'])
    c.put(c.pixel(x - squash, y - 1), K['white'])
    if glint is not None:
        band = face & (np.abs(dx - dy - glint) < 1.2)
        c.put(band, K['steel4'])
        g.add(band, L['white'], 0.6)
    if flash > 0:
        c.put(m, K['white'], flash)
        g.add(m, L['white'], 0.6 * flash)
    return m


def parada_frame(f):
    """4 block: an enemy's crimson slash sweeps down at her buckler and dies on it in a spray of sparks; the ward rings
    out from the steel."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arena(c, g, t)
    bx, by = PA_BUCKLER
    age = f - PA_HIT
    jolt = -1 if age in (0, 1) else 0
    glint = -14 + (f - 10) * 7 if 10 <= f <= 13 else None
    buckler(c, g, bx + jolt, by, r=11.0, squash=0.85, glint=glint, flash=0.5 if age == 0 else 0.0)
    heads = {5: 1.6, 6: 2.1, 7: 2.6, 8: 3.05, 9: 3.05}                # the slash, round a centre up and right
    if f in heads:
        a = 1.0 if f < 9 else 0.45
        crescent(c, g, 65, 28, 24, heads[f], 1.4 if f < 8 else 1.0, 1, 7.0 if f < 9 else 4.0,
                 (KG['crim1'], KG['crim2'], KG['crim4'], KG['crim5']), LG['crimson'], a=a)
    hx, hy = bx + 10, by - 2
    if age == 0:
        star4(c, g, hx, hy, 8, core=K['white'], col=K['steel4'], edge=K['steel3'], light=L['white'], gain=1.4)
    sparks(c, g, f, PA_HIT, hx, hy, 2201, 14, (1.2, 2.8), 7, STEEL_SPARKS, L['white'], gravity=0.18, spread=(-1.3, 1.5))
    sparks(c, g, f, PA_HIT, hx, hy, 2203, 6, (0.8, 1.8), 5, CRIM_SPARKS, LG['crimson'], gravity=0.12, spread=(-0.6, 1.0))
    sound_rings(c, g, hx, hy, age, life=5, ang=0.0, spread=0.7, col=K['steel3'], light=L['white'])
    ward_rings(c, g, bx, by, age, size=16, life=10)
    motes(c, g, t, 2205, 6, (4, 8, 84, 48), K['steel3'], KG['crim4'], L['warm'], gain=0.35)
    vignette(c, 0.72)
    if age == 0:
        shake(c, g, -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Puñetazo
PU_SIGIL = (66.0, 31.0)
PU_HIT = 8
PU_X = {4: 23, 5: 21, 6: 36, 7: 48, 8: 53, 9: 51, 10: 48, 11: 44}


def wrapped_fist(c, g, x, y, a=1.0, flash=0.0, s=1.3):
    """A bare fist with linen hand wraps, seen from the side, punching to the right; (x, y) = the knuckles' middle."""
    dx, dy = (c.x - x) / s, (c.y - y) / s
    fist = (dx >= -7) & (dx <= 1) & (dy >= -5) & (dy <= 4)
    fist |= (np.hypot(dx - 0.5, dy + 0.5) <= 4.6) & (dx >= 0)
    back = (dx >= -9) & (dx <= -3) & (dy >= -6) & (dy <= 2.5)
    thumb = (dx >= -6) & (dx <= 0) & (dy >= 2) & (dy <= 5.5)
    wrist = (dx >= -17) & (dx <= -8) & (np.abs(dy + 0.5) <= 4.0 + (-8 - dx) * 0.1)
    m = fist | back | thumb | wrist
    c.put(outline_mask(m), K['ink'], a)
    hand = fist | thumb
    c.put(hand, SKIN[1], a)
    c.put(hand & (dy < -1), SKIN[2], a)
    c.put(hand & (dy < -3.5), SKIN[3], a)
    c.put(thumb & (dy > 3.5), SKIN[0], a)
    for fy in (-2.5, 0.0, 2.5):                                     # the curled fingers
        c.put(fist & (np.abs(dy - fy) < 0.4) & (dx > -2), SKIN[0], a)
    c.put(fist & (dx > 1.5) & (dy < -2.5), SKIN[3], a)
    wraps = (back | wrist | (fist & (dx < -2.5))) & ~thumb
    band = ((dx + dy * 0.6) % 3) < 1.4
    c.put(wraps, KG['linen1'], a)
    c.put(wraps & band, KG['linen2'], a)
    c.put(wraps & band & (dy < -2), KG['linen3'], a)
    c.put(wrist & (dx < -15.5), KG['linen0'], a)
    if flash > 0:
        c.put(fist & (dx > -1), K['white'], flash * a)
        g.add(fist & (dx > -1), L['warm'], 0.6 * flash)
    return m


def punio_frame(f):
    """5 damage: a wrapped fist draws back and throws a straight punch into the sigil."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    arena_night(c, g, t)
    sx, sy = PU_SIGIL
    age = f - PU_HIT
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    if f in PU_X:
        x = PU_X[f]
    elif 12 <= f <= 16:
        x = lerp(44, 26, ease_in_out((f - 11) / 5.0))
    else:
        x = 26
    y = sy + 1 + (math.sin(t * 4 * math.pi) * 0.8 if f < 4 or f > 16 else 0)
    if f in (6, 7):                                                 # the punch: after-images and speed lines
        for k in (2, 1):
            wrapped_fist(c, g, x - k * 7, round(y), a=0.25 * (3 - k))
        speed_lines(c, g, x - 18, y, 1, 0, 1, 2301 + f, count=6, spread=8, length=(6, 12))
    wrapped_fist(c, g, x, round(y), flash=0.8 if age == 0 else 0.0)
    hx = sx - 5
    if 0 <= age <= 3:
        star4(c, g, hx, sy, {0: 10, 1: 7, 2: 4, 3: 2}[age], core=K['white'], col=KG['spoil3'], edge=KG['spoil2'], light=L['warm'], gain=1.3)
    sound_rings(c, g, hx, sy, age, life=6, ang=0.0, spread=0.8)
    strike_ring(c, g, sx, sy, age, KG['spoil3'], L['warm'], life=4)
    sparks(c, g, f, PU_HIT, hx, sy, 2303, 10, (1.0, 2.4), 6, FORGE_SPARKS, L['warm'], gravity=0.15, spread=(-1.2, 1.2))
    motes(c, g, t, 2305, 6, (4, 8, 84, 48), KG['spoil3'], K['steel3'], L['warm'], gain=0.35)
    vignette(c, 0.72)
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Visión
VI_BALL = (64.0, 25.0)


def crystal_ball(c, g, x, y, r, t, eye=0.0):
    """A crystal ball on a brass stand, violet mist turning inside; `eye` opens an eye in the mist."""
    stand = c.poly([(x - 5, y + r + 3), (x + 5, y + r + 3), (x + 3, y + r - 1), (x - 3, y + r - 1)])
    c.put(outline_mask(stand), K['ink'])
    c.put(stand, KG['gold1'])
    c.put(stand & (c.x < x - 1), KG['gold2'])
    c.put(stand & (c.y < y + r + 0.5), KG['gold3'])
    ball = c.disc(x, y, r)
    dx, dy = c.x - x, c.y - y
    d = np.hypot(dx, dy)
    ang = np.arctan2(dy, dx)
    c.put(outline_mask(ball), K['ink'])
    c.put(ball, K['vio1'])
    mist = ball & (((ang / (2 * math.pi) * 2 + d * 0.15 - t * 2) % 1) < 0.38)
    c.put(mist, K['vio3'], 0.8)
    c.put(mist & (d < r * 0.55), K['violet2'], 0.7)
    c.put(ball & (np.abs(d - (r - 0.8)) < 0.5) & (dx + dy < -r * 0.6), K['violet3'])
    g.add(ball, L['violet'], 0.25 + 0.5 * eye)
    if eye > 0.05:
        h = 3.4 * eye
        almond = (np.abs(dx) <= 5.5) & (np.abs(dy) <= h * (1 - (dx / 5.5) ** 2))
        c.put(outline_mask(almond) & ball, K['violet0'])
        c.put(almond, K['moon2'])
        iris = almond & (d <= 2.4)
        c.put(iris, K['cyan3'])
        c.put(iris & (d <= 1.0), K['ink'])
        g.add(iris, L['cyan'], 0.9 * eye)
    c.put(c.disc(x - r * 0.45, y - r * 0.45, 1.3), K['moon1'], 0.9)
    return ball


def vision_frame(f):
    """Draw 2, for no mana: on the fortune-teller's table a crystal ball clouds over, an eye opens in its mist, and two
    cards it has seen rise out of it."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    card_table(c, g, t)
    bx, by = VI_BALL
    eye = {2: 0.3, 3: 0.7, 4: 1.0, 5: 1.0, 6: 1.0, 7: 1.0, 8: 0.9, 9: 0.6, 10: 0.25}.get(f, 0.0)
    ball = crystal_ball(c, g, bx, by, 8.5, t, eye)
    for j, ox in enumerate((-3.5, 3.5)):                            # the two cards take shape in the glass
        a = f - 6 - j
        if 0 <= a <= 4:
            paint_card(c, g, bx + ox, by + 1, 0.7, alpha=min(1.0, (a + 1) / 3.0) * 0.8, glow=0.6, keep=ball, size=0.7)
    if f == 4:
        star4(c, g, bx, by, 4, core=K['white'], col=K['cyan4'], edge=K['cyan3'])
    rising_card(c, g, f, 11, bx - 7, by - 2, by - 16, life=8, seed=71)
    rising_card(c, g, f, 13, bx + 7, by - 2, by - 16, life=8, seed=72)
    converge(c, g, f, bx, by, 1, 4, 2401, 8, 12, (K['violet4'], K['violet2']), L['violet'])
    motes(c, g, t, 2403, 6, (4, 8, 84, 48), K['violet3'], K['cyan3'], L['violet'], gain=0.4)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Absorción
AB_C = (44.0, 28.0)
AB_OUT = 11


def vortex(c, g, x, y, r, t, k=1.0, flash=0.0):
    """A small violet whirlpool in the air: spiral arms round a dark eye."""
    dx, dy = c.x - x, (c.y - y) * 1.2
    d = np.hypot(dx, dy)
    ang = np.arctan2(dy, dx)
    arms = (ang / (2 * math.pi) * 2 + np.log(np.maximum(d, 0.8)) * 1.6 + t * 4) % 1
    disk = d <= r
    c.put(disk & (arms < 0.5), K['violet1'], 0.8 * k)
    c.put(disk & (arms < 0.28) & (d < r * 0.85), K['violet2'], k)
    c.put(disk & (arms < 0.12) & (d < r * 0.65), K['violet3'], k)
    eye = d <= max(1.2, r * 0.22)
    c.put(dilate(eye) & ~eye, K['violet4'], k)
    c.put(eye, KG['void0'])
    g.add(disk & (arms < 0.28), L['violet'], 0.4 * k + flash)
    if flash > 0:
        c.put(eye, K['white'])
        g.add(c.disc(x, y, r), L['violet'], flash)


def absorcion_frame(f):
    """Draw 3: a whirlpool opens in the misty clearing and swallows the motes of light around it, swells, and spins
    three cards out."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    misty_clearing(c, g, t)
    x, y = AB_C
    if f <= AB_OUT:
        r = 6 + 5 * ease_in_out(f / AB_OUT)
    else:
        r = 11 - 5 * ease_in_out(min(1.0, (f - AB_OUT) / 6.0))
    vortex(c, g, x, y, r, t, flash=0.8 if f == AB_OUT else 0.0)
    for born, seed in ((0, 2501), (4, 2503), (17, 2505)):
        converge(c, g, f, x, y, born, 7, seed, 10, 30, (K['violet4'], K['cyan3']), L['violet'])
    if f == AB_OUT:
        star4(c, g, x, y, 8, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.3)
    fan_out(c, g, f, AB_OUT + 1, x, y, ((20, 14), (44, 8), (68, 14)), life=6)
    sparks(c, g, f, AB_OUT, x, y, 2507, 12, (0.8, 2.0), 6, (K['violet4'], K['violet3'], K['violet1']), L['violet'], gravity=0.05)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Escudo Sólido
ES_C = (64.0, 34.0)


def plank_shield(c, g, cx, cy, sx=1.0, glint=None, flash=0.0):
    """A plain heater shield of oak planks with an iron rim and boss (no device: anyone's shield)."""
    lab = heater_labels(c, cx, cy, W=10.0, H=26.0, sx=sx)
    m = lab > 0
    dx, dy = (c.x - cx) / max(sx, 0.2), c.y - cy
    light = -(dx * 0.75 + dy * 0.6)
    rim = lab == 1
    field = m & ~rim
    c.put(outline_mask(m), K['ink'])
    c.put(field, KG['oak2'])
    c.put(field & (light > 3), KG['oak3'])
    c.put(field & (light < -8), KG['oak1'])
    c.put(field & ((np.round(dx) % 5) == 0), KG['oak1'])
    c.put(rim, KG['iron1'])
    c.put(rim & (light > -3), KG['iron2'])
    c.put(rim & (light > 7), KG['iron3'])
    band = field & (np.abs(dy + 2) <= 0.8)
    c.put(band, KG['iron1'])
    c.put(band & (light > 0), KG['iron2'])
    boss = c.disc(cx, cy - 2, 3.0 * max(sx, 0.3) + 0.4) & m
    c.put(boss, KG['iron2'])
    c.put(boss & (c.x < cx), KG['iron3'])
    c.put(c.pixel(cx - sx, cy - 3), K['white'])
    if glint is not None:
        gl = m & (np.abs((dx + dy) - glint) <= 1.3)
        c.put(gl, K['steel4'])
        g.add(gl, L['white'], 0.6)
    if flash > 0:
        c.put(rim | boss, K['white'], flash)
    return m


def escudo_solido_frame(f):
    """5 block and draw 1: an oak shield turns to face the blow, locks with a glint of its iron, the ward settles on it
    and a card rises from behind it."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    armory(c, g, t)
    cx, cy = ES_C
    if f <= 2 or f >= 21:
        sx = 0.5
    elif f <= 5:
        sx = 0.5 + 0.5 * ease_out((f - 2) / 3.0)
    elif f >= 17:
        sx = 1.0 - 0.5 * ease_in_out((f - 16) / 5.0)
    else:
        sx = 1.0
    glint = -20 + (f - 6) * 9 if 6 <= f <= 10 else None
    plank_shield(c, g, cx, cy, sx, glint, flash=0.4 if f == 6 else 0.0)
    if f == 6:
        star4(c, g, cx - 5, cy - 10, 5, core=K['white'], col=K['steel4'], edge=K['steel3'], light=L['white'])
    dust_puffs(c, cx, 52, f, 6, 4, 8, rise=0.3, life=5, seed=2601)
    ward_rings(c, g, cx, cy, f - 6, size=14, life=11)
    rising_card(c, g, f, 10, cx - 16, cy + 4, cy - 14, life=8, seed=73)
    motes(c, g, t, 2603, 6, (4, 8, 84, 48), K['steel3'], K['cyan3'], L['white'], gain=0.3)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Golpe Férreo
GF_PIVOT = (26.0, 54.0)
GF_SIGIL = (60.0, 34.0)
GF_L = 32.0
GF_HIT = 8
GF_ANG = {4: -2.05, 5: -2.2, 6: -1.5, 7: -0.95, 8: -0.56, 9: -0.6, 10: -0.66}
GF_REST = -1.85


def gf_angle(f):
    if f in GF_ANG:
        return GF_ANG[f]
    if 11 <= f <= 17:
        return lerp(-0.66, GF_REST, ease_in_out((f - 10) / 7.0))
    return GF_REST


def mace(c, g, px, py, ang, length=GF_L, glow=0.0):
    """A flanged iron mace on an oak haft, gripped at (px, py), its head `length` along `ang` (screen radians)."""
    ux, uy = math.cos(ang), math.sin(ang)
    dx, dy = c.x - px, c.y - py
    along = dx * ux + dy * uy
    across = -dx * uy + dy * ux
    haft = (along >= -5) & (along <= length - 2) & (np.abs(across) <= 1.2)
    hx, hy = px + ux * length, py + uy * length
    hd = np.hypot(c.x - hx, c.y - hy)
    la = np.arctan2(c.y - hy, c.x - hx) - ang
    head = hd <= 4.2 + 2.0 * np.clip(np.cos(la * 6), 0, 1) ** 6
    m = haft | head
    c.put(outline_mask(m), K['ink'])
    c.put(haft, KG['oak2'])
    c.put(haft & (across < 0), KG['oak3'])
    grip = haft & (along <= 7)
    c.put(grip, KG['grip1'])
    c.put(grip & ((along % 2.5) < 1.0), KG['oak0'])
    pommel = c.disc(px - ux * 5.5, py - uy * 5.5, 1.6)
    c.put(pommel, KG['iron2'])
    lit = (c.x - hx) + (c.y - hy) < 0
    c.put(head, KG['iron1'])
    c.put(head & lit, KG['iron2'])
    c.put(head & lit & (hd < 3.0), KG['iron3'])
    c.put(c.pixel(hx - 1.5, hy - 1.5), K['white'])
    c.put(head & (hd > 4.4), KG['iron0'], 0.5)
    if glow > 0:
        c.put(head, KG['spoil2'], glow * 0.6)
        g.add(head, L['warm'], glow)
    return hx, hy


def golpe_ferreo_frame(f):
    """9 damage: an iron mace is raised high, swung down in one heavy arc and crashes into the sigil in front of the
    forge, throwing sparks."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    forge_night(c, g, t)
    sx, sy = GF_SIGIL
    px, py = GF_PIVOT
    age = f - GF_HIT
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    ang = gf_angle(f)
    if f in (6, 7, 8):                                              # the smear of the swing
        prev = gf_angle(f - 1)
        crescent(c, g, px, py, GF_L + 4, -ang, abs(ang - prev), -1, 7.0,
                 (K['steel0'], K['steel1'], K['steel2'], K['steel3']), L['white'], a=0.8, gain=0.4)
    hx, hy = mace(c, g, px, py, ang, glow=0.8 if age == 0 else 0.0)
    cx, cy = sx - 6, sy
    if 0 <= age <= 4:
        star4(c, g, cx, cy, {0: 12, 1: 9, 2: 6, 3: 3, 4: 2}[age], core=K['white'], col=KG['spoil3'], edge=KG['spoil2'], light=L['warm'], gain=1.4)
    strike_ring(c, g, sx, sy, age, KG['spoil3'], L['warm'], life=5)
    falling_sparks(c, g, f, GF_HIT, cx, cy, 2701, 16, (1.2, 3.2), 9, FORGE_SPARKS, L['warm'], 52, (-0.4, 3.0))
    smoke(c, f, GF_HIT + 2, sx, sy + 2, 4, 8, seed=2703, spread=3)
    motes(c, g, t, 2705, 8, (4, 8, 84, 48), KG['spoil3'], KG['spoil2'], L['warm'], gain=0.45)
    vignette(c, 0.72)
    if age in (0, 1):
        shake(c, g, 1 if age == 0 else -1, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Guardia Sólida
GS_X, GS_TOP, GS_BOT, GS_W = 32.0, 18.0, 50.0, 9.0
GS_ARROWS = ((5, (34.0, 26.0)), (7, (29.0, 35.0)), (9, (36.0, 42.0)))


def tower_shield(c, g, x, y0, y1, w, flash=0.0):
    """A tall oak tower shield standing on the walk: bowed planks, two iron bands, a boss."""
    dx = c.x - x
    m = (np.abs(dx) <= w) & (c.y >= y0) & (c.y <= y1)
    m &= ~((np.abs(dx) > w - 1.5) & ((c.y < y0 + 1.5) | (c.y > y1 - 1.5)))
    k = dx / w
    c.put(outline_mask(m), K['ink'])
    c.put(m, KG['oak2'])
    c.put(m & (k < -0.25), KG['oak3'])
    c.put(m & (k > 0.6), KG['oak1'])
    c.put(m & ((np.round(dx + w) % 4) == 0), KG['oak1'])
    rim = m & ~erode(m)
    c.put(rim, KG['iron1'])
    c.put(rim & (k < 0), KG['iron2'])
    for yb in (y0 + 5, y1 - 5):
        band = m & (np.abs(c.y - yb) <= 0.8)
        c.put(band, KG['iron1'])
        c.put(band & (k < 0), KG['iron2'])
        for rx in (-w + 2, 0, w - 2):
            c.put(c.pixel(x + rx, yb), KG['iron3'])
    my = (y0 + y1) / 2
    boss = c.disc(x, my, 3.0)
    c.put(outline_mask(boss) & m, KG['iron0'])
    c.put(boss, KG['iron2'])
    c.put(boss & (c.x < x) & (c.y < my), KG['iron3'])
    c.put(c.pixel(x - 1, my - 1), K['white'])
    if flash > 0:
        c.put(rim | boss, K['white'], flash)
    return m


def guardia_solida_frame(f):
    """8 block: on the rampart a tower shield takes a volley; three enemy arrows thud into its planks and stick, and
    the ward closes round it."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    rampart_night(c, g, t)
    hits = [born + 3 for born, _ in GS_ARROWS]
    jolt = 1 if f in hits else 0
    tower_shield(c, g, GS_X - jolt, GS_TOP, GS_BOT, GS_W, flash=0.35 if f in hits else 0.0)
    for i, (born, (hx, hy)) in enumerate(GS_ARROWS):
        x0, y0 = 96.0, 2.0 + i * 8
        ang = math.atan2(hy - y0, hx - x0)
        a = f - born
        if 0 <= a < 3:                                              # in flight
            u = (a + 1) / 3.0
            arrow_w(c, g, lerp(x0, hx, u), lerp(y0, hy, u), ang)
            tail = c.line(lerp(x0, hx, u) - math.cos(ang) * 12, lerp(y0, hy, u) - math.sin(ang) * 12, lerp(x0, hx, u) - math.cos(ang) * 22, lerp(y0, hy, u) - math.sin(ang) * 22)
            c.put(tail, K['steel3'], 0.6)
            g.add(tail, L['white'], 0.3)
        elif 3 <= a and f <= 20:                                    # stuck in the planks, quivering at first
            q = {3: 0.12, 4: -0.08, 5: 0.04}.get(a, 0.0)
            arrow_w(c, g, hx - jolt, hy, ang + q, a=1.0 if f <= 17 else 1 - (f - 17) / 4.0)
        if a == 3:
            star4(c, g, hx, hy, 6, core=K['white'], col=K['steel4'], edge=KG['oak3'], light=L['warm'], gain=1.2)
        sparks(c, g, f, born + 3, hx, hy, 2803 + i, 6, (0.6, 1.6), 5, (KG['oak3'], KG['oak2'], KG['oak1']), L['warm'], gravity=0.25, spread=(-0.8, 1.6), gain=0.4)
    ward_rings(c, g, GS_X, (GS_TOP + GS_BOT) / 2, f - 12, size=16, life=9)
    motes(c, g, t, 2807, 6, (4, 8, 84, 48), K['steel3'], K['cyan3'], L['white'], gain=0.3)
    vignette(c, 0.72)
    if f in hits:
        shake(c, g, -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Impulso
IM_WARD = (58.0, 34.0)
IM_X = {1: -4, 2: 10, 3: 26, 4: 40, 5: 52}


def impulso_frame(f):
    """6 block and draw 1: a streak of blue light dashes across the moor, skids to a stop in a burst that becomes the
    ward, and flings a card up."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    moor(c, g, t)
    wx, wy = IM_WARD
    stop = 6
    if f in IM_X:
        x = IM_X[f]
        px = IM_X.get(f - 1, x - 14)
        comet(c, g, x, wy, px - 8, wy + 1, BLUE, LB, r=2.6, gain=1.2)
        speed_lines(c, g, x - 10, wy, 1, 0, 1, 2901 + f, count=7, spread=8, length=(6, 14))
        for j in range(3):                                          # the grass flattened in its wake
            gx = x - 6 - j * 6
            m = c.line(gx, 50, gx - 3, 49)
            c.put(m, KB['b2'], 0.6 / (j + 1))
    if f == stop:
        star4(c, g, wx, wy, 9, core=K['white'], col=KB['b3'], edge=KB['b2'], light=LB, gain=1.4)
        c.put(c.disc(wx, wy, 4), KB['b3'], 0.7)
    dust_puffs(c, wx - 2, 50, f, stop, 5, 7, rise=0.5, life=6, seed=2903)
    sparks(c, g, f, stop, wx, wy, 2905, 10, (0.8, 2.0), 6, (KB['b3'], KB['b2'], KB['b1']), LB, gravity=0.1)
    ward_rings(c, g, wx, wy, f - stop, size=13, life=11)
    rising_chevrons(c, g, f, wx + 12, wy + 2, stop + 1, 7, KB['b3'], LB, count=2)
    rising_card(c, g, f, stop + 3, wx + 2, wy - 2, wy - 22, life=8, seed=74)
    motes(c, g, t, 2907, 6, (4, 8, 84, 48), KB['b3'], K['cyan3'], LB, gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Patada
PT_SIGIL = (65.0, 31.0)
PT_HIT = 8
PT_POSE = {4: (18, 48, 0.4), 5: (25, 42, 0.95), 6: (37, 38, 1.35), 7: (49, 37, 1.52), 8: (57, 37, 1.57),
           9: (55, 38, 1.5), 10: (51, 40, 1.3), 11: (45, 44, 1.0), 12: (37, 48, 0.6), 13: (29, 51, 0.25),
           14: (22, 52, 0.08), 15: (18, 52, 0.0)}
PT_REST = (16, 52, 0.0)
PT_S = 1.75


class Turned:
    """The canvas seen through a rotation about (px, py) by phi (radians, counter-clockwise on screen) and a scale, so
    that a shape painted from c.x / c.y (rogue_pool_art_4.paint_boot) comes out turned: the whole boot is computed
    again in each frame's pose."""

    def __init__(self, c, px, py, phi, k=1.0):
        self._c = c
        co, si = math.cos(phi), math.sin(phi)
        dx, dy = c.x - px, c.y - py
        self.x = px + (dx * co - dy * si) * k
        self.y = py + (dx * si + dy * co) * k
        self.w, self.h = c.w, c.h

    def put(self, *a, **kw):
        return self._c.put(*a, **kw)


def patada_frame(f):
    """7 damage: a boot lifts off the dojo floor, chambers and drives its sole into the sigil."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    dojo(c, g, t)
    sx, sy = PT_SIGIL
    age = f - PT_HIT
    foe_sigil(c, g, sx, sy, t, hit=age if age >= 0 else -99, r=6.5)
    x, y, phi = PT_POSE.get(f, PT_REST)
    if f in (6, 7):
        speed_lines(c, g, x - 16, y - 6, 1, -0.05, 1, 3001 + f, count=6, spread=9, length=(6, 12))
        arc = ellipse_ring(c, x - 8, y + 4, 14, 10, 0.6) & (c.x < x) & (c.y > y - 4) & (c.y < y + 12)
        c.put(arc, K['steel3'], 0.5)
        g.add(arc, L['white'], 0.3)
    paint_boot(Turned(c, x, y, phi, BOOT_S / PT_S), g, x, y)
    hx = sx - 6
    if 0 <= age <= 3:
        star4(c, g, hx, sy, {0: 10, 1: 7, 2: 4, 3: 2}[age], core=K['white'], col=K['steel4'], edge=K['steel3'], light=L['white'], gain=1.3)
    sound_rings(c, g, hx, sy, age, life=6, ang=0.0, spread=0.8, col=K['steel3'], light=L['white'])
    strike_ring(c, g, sx, sy, age, K['steel3'], L['white'], life=4)
    sparks(c, g, f, PT_HIT, hx, sy, 3003, 10, (1.0, 2.4), 6, STEEL_SPARKS, L['white'], gravity=0.15, spread=(-1.2, 1.2))
    if f in (4, 14):
        dust_puffs(c, x + 4, 52, f, f, 3, 4, rise=0.3, life=4, seed=3005 + f)
    motes(c, g, t, 3007, 6, (4, 8, 84, 48), K['steel3'], K['violet3'], L['white'], gain=0.3)
    vignette(c, 0.72)
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Retribución
RT_PILE = (18.0, 46.0)
RT_WARD = (60.0, 32.0)
RT_SHOTS = (3, 5, 7, 9)


def retribucion_frame(f):
    """2 block for each card in the discard pile: the four discarded cards light one after another, each sends a shard
    of blue light across the alley and the ward grows one ring for each; then it closes."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    lantern_alley(c, g, t)
    px, py = RT_PILE
    wx, wy = RT_WARD
    discard_pile(c, g, px, py, 4)
    n = 0
    for i, born in enumerate(RT_SHOTS):
        cy = py - i                                                 # the i-th card of the pile from the bottom
        if f == born:
            star4(c, g, px + (-1, 1, 0, 2)[i], cy - 9, 4, core=K['white'], col=KB['b3'], edge=KB['b2'], light=LB)
            g.add(c.disc(px, cy, 8), LB, 0.4)
        a = f - born
        if 0 <= a <= 1:
            u = ease_in_out((a + 1) / 2.0)
            x0, y0 = px + 4, cy - 6
            hx, hy = lerp(x0, wx, u), lerp(y0, wy, u) - math.sin(u * math.pi) * 8
            tx, ty = lerp(x0, wx, max(0.0, u - 0.4)), lerp(y0, wy, max(0.0, u - 0.4)) - math.sin(max(0.0, u - 0.4) * math.pi) * 8
            comet(c, g, hx, hy, tx, ty, BLUE, LB, r=1.6)
        if f >= born + 2:
            n += 1
    keep = 1.0 if f <= 19 else max(0.0, 1 - (f - 19) / 3.0)
    for i in range(n if f <= 22 else 0):                            # one ring of the ward per discarded card
        ring = diamond_ring(c, wx, wy, 5 + i * 3.5, 0.6, squash=0.85)
        new = f == RT_SHOTS[i] + 2
        c.put(ring, KB['b3'] if new else KB['b2'], keep)
        c.put(ring & (((c.x + c.y + f * 2) % 7) < 2), KB['b3'], keep)
        g.add(ring, LB, (1.0 if new else 0.5) * keep)
        if new:
            star4(c, g, wx, wy - 5 - i * 3.5, 3, core=K['white'], col=KB['b3'], edge=KB['b2'], light=LB)
    if f == 12:
        star4(c, g, wx, wy, 7, core=K['white'], col=KB['b3'], edge=KB['b2'], light=LB, gain=1.3)
    ward_rings(c, g, wx, wy, f - 12, size=18, life=7)
    motes(c, g, t, 3101, 6, (4, 8, 84, 48), KB['b3'], K['violet3'], LB, gain=0.35)
    vignette(c, 0.72)
    return c, g


# ---------------------------------------------------------------------------------------- Fortaleza
FO_X0, FO_X1, FO_BASE = 14, 74, 52
FO_ROWS = 5
FO_UP = 2                                                           # row k rises on frame FO_UP + k
FO_DOWN = 17                                                        # and sinks again from the top down


def fortaleza_frame(f):
    """14 block: a stone wall with a gate and battlements rises out of the field course by course, the great ward
    settles on it, then it sinks back into the ground."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    dusk_field(c, g, t)
    rows = FO_ROWS + 1                                              # five courses and the merlons
    shown = []
    for k in range(rows):
        up, down = FO_UP + k, FO_DOWN + (rows - 1 - k)
        if up <= f < down:
            shown.append(k)
    wall = np.zeros((AH, AW), bool)
    fresh = np.zeros((AH, AW), bool)
    for k in shown:
        y1 = FO_BASE - 4 * k
        y0 = y1 - 3
        m = (c.x >= FO_X0) & (c.x <= FO_X1) & (c.y >= y0) & (c.y <= y1 + 0.99)
        if k == rows - 1:                                           # merlons
            m &= ((np.floor(c.x - FO_X0) % 8) < 5)
        wall |= m
        if f == FO_UP + k:
            fresh |= m
    gate = (np.abs(c.x - 44) <= 5) & (c.y >= FO_BASE - 9) | (c.disc(44, FO_BASE - 9, 5) & (c.y < FO_BASE - 9))
    gate &= c.y <= FO_BASE + 0.99
    if wall.any():
        body = wall & ~gate
        c.put(outline_mask(wall), K['ink'])
        c.put(body, KG['stone2'])
        row = np.floor((FO_BASE + 1 - c.y) / 4)
        joint = ((np.floor(c.x) + row * 3) % 6) == 0
        c.put(body & (((c.y - FO_BASE + 0.0) % 4) < 1), KG['stone1'])
        c.put(body & joint, KG['stone1'])
        c.put(body & (c.x < 34) & ~joint & (((c.y - FO_BASE) % 4) >= 1), KG['stone3'], 0.45)
        c.put(wall & ~shift(wall, 0, 1) & ~gate, KG['stone3'])
        c.put(wall & gate, K['ink'])
        c.put(wall & gate & (c.y > FO_BASE - 5), K['night1'])
        c.put(fresh & ~gate, K['white'], 0.35)
        g.add(fresh, L['white'], 0.3)
    for k in range(rows):
        if f == FO_UP + k:
            dust_puffs(c, FO_X0 + 2, FO_BASE, f, f, 3, 3, rise=0.4, life=5, seed=3201 + k)
            dust_puffs(c, FO_X1 - 2, FO_BASE, f, f, 3, 3, rise=0.4, life=5, seed=3211 + k)
    if FO_DOWN <= f <= FO_DOWN + rows:
        dust_puffs(c, 44, FO_BASE, f, FO_DOWN, 6, 26, rise=0.3, life=7, seed=3221)
    top = FO_UP + rows
    if f == top:
        star4(c, g, 44, FO_BASE - 4 * rows - 2, 6, core=K['white'], col=KB['b3'], edge=KB['b2'], light=LB, gain=1.3)
    ward_rings(c, g, 44, FO_BASE - 12, f - top, size=24, squash=0.8, life=10)
    motes(c, g, t, 3231, 6, (4, 8, 84, 48), K['steel3'], KB['b3'], LB, gain=0.3)
    vignette(c, 0.72)
    if FO_UP <= f < top:
        shake(c, g, 0, 1 if f % 2 else -1)
    return c, g


# ---------------------------------------------------------------------------------------- Golpe Mortal
GM_SIGIL = (50.0, 36.0)
GM_CUT = 9
GM_CENTRE = (30.0, 10.0)
GM_R = 33.0


def death_mark(c, g, x, y, k, beat=0.0):
    """A crimson skull, the sign of a killing blow."""
    if k <= 0:
        return
    s = 1.0 + 0.15 * beat
    cran = c.disc(x, y, 4.4 * s) & (c.y <= y + 1.5 * s)
    jaw = (np.abs(c.x - x) <= 2.8 * s) & (c.y > y + 1) & (c.y <= y + 4.5 * s)
    m = cran | jaw
    eyes = c.disc(x - 1.8 * s, y, 1.2 * s) | c.disc(x + 1.8 * s, y, 1.2 * s)
    nose = c.pixel(x, y + 2)
    teeth = jaw & (np.abs(c.y - (y + 3.3 * s)) < 0.5) & ((np.floor(c.x) % 2) == 0)
    c.put(outline_mask(m), KG['crim0'], k)
    c.put(m, KG['crim3'], k)
    c.put(m & (c.x < x - 1) & (c.y < y - 1), KG['crim5'], k)
    c.put(eyes | nose | teeth, KG['crim0'], k)
    g.add(m, LG['crimson'], (0.6 + 0.8 * beat) * k)
    g.add(eyes, LG['crimson'], 0.5 * k)


def golpe_mortal_frame(f):
    """22 damage: a crimson skull marks the sigil and beats, the battlefield darkens, and one great slash cuts the
    sigil in two; the halves slide apart and fade."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    battlefield(c, g, t)
    sx, sy = GM_SIGIL
    if 5 <= f < GM_CUT:
        c.put(c.rect(0, 0, AW - 1, AH - 1), K['night0'], 0.3 * (f - 4) / 4)
    rx, ry = (sx - GM_CENTRE[0]) / GM_R, (sy - GM_CENTRE[1]) / GM_R       # radial direction of the cut
    if f < GM_CUT:
        foe_sigil(c, g, sx, sy, t, r=7.0)
    elif f < 17:                                                    # cut in two
        tc, tg = Canvas(AW, AH), Canvas(AW, AH)
        foe_sigil(tc, tg, sx, sy, t, hit=f - GM_CUT, r=7.0)
        side = (c.x - sx) * rx + (c.y - sy) * ry
        a = f - GM_CUT
        d = 1.0 + a * 1.2
        fade = 1.0 if a < 4 else 1 - (a - 3) / 5.0
        for sgn in (-1, 1):
            half = Canvas(AW, AH)
            half.px = tc.px.copy()
            half.px[(side * sgn) < 0.3 * sgn, 3] = 0
            half.px[..., 3] *= fade
            ox = round(rx * d * sgn)
            oy = round(ry * d * sgn + (0.15 * a * a if sgn > 0 else 0))
            c.paste(half, ox, oy)
    elif f >= 19:
        foe_sigil(c, g, sx, sy, t, r=7.0, a=0.9 * (f - 18) / 5.0)
    beat = {4: 1.0, 5: 0.4, 6: 1.0, 7: 0.5, 8: 0.8}.get(f, 0.0)
    if 2 <= f < GM_CUT:
        death_mark(c, g, sx, sy - 15, min(1.0, (f - 1) / 3.0), beat)
    sparks(c, g, f, GM_CUT, sx, sy - 15, 3303, 10, (0.8, 2.0), 6, CRIM_SPARKS, LG['crimson'], gravity=0.15)
    if 5 <= f <= 8:
        converge(c, g, f, sx, sy, 5, 4, 3305, 10, 18, (KG['crim4'], KG['crim1']), LG['crimson'])
    heads = {8: (-0.45, 0.45, 0.8), 9: (-1.25, 1.1, 1.0), 10: (-1.75, 1.1, 0.55)}
    if f in heads:
        head, length, a = heads[f]
        crescent(c, g, GM_CENTRE[0], GM_CENTRE[1], GM_R, head, length, -1, 6.0,
                 (KG['crim1'], KG['crim3'], KG['crim5'], K['white']), LG['crimson'], a=a, gain=1.3)
    age = f - GM_CUT
    if age == 0:
        c.put(c.rect(0, 0, AW - 1, AH - 1), KG['crim2'], 0.3)
        star4(c, g, sx, sy, 14, core=K['white'], col=KG['crim5'], edge=KG['crim3'], light=LG['crimson'], gain=1.6)
    elif 1 <= age <= 3:
        star4(c, g, sx, sy, {1: 9, 2: 5, 3: 2}[age], core=K['white'], col=KG['crim5'], edge=KG['crim3'], light=LG['crimson'])
    if 0 <= age <= 3:                                               # the cut line glows
        tx, ty = ry, -rx
        cut = c.line(sx - tx * 10, sy - ty * 10, sx + tx * 10, sy + ty * 10)
        c.put(cut, K['white'] if age == 0 else KG['crim5'], 1 - age / 4)
        g.add(cut, LG['crimson'], 1 - age / 4)
    falling_sparks(c, g, f, GM_CUT, sx, sy, 3307, 18, (1.2, 3.2), 10, CRIM_SPARKS, LG['crimson'], 52, (0.0, 3.14))
    smoke(c, f, GM_CUT + 3, sx, sy + 2, 6, 9, seed=3309, spread=5, cols=(KG['crim0'], KG['crim1']))
    motes(c, g, t, 3311, 7, (4, 8, 84, 48), KG['crim4'], K['violet3'], LG['crimson'], gain=0.4)
    vignette(c, 0.75)
    if age in (0, 1):
        shake(c, g, 2 if age == 0 else -1, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Poder Oculto
PO_C = (44.0, 37.0)
PO_OPEN = 10
PO_CLOSE = 18


def geode(c, g, x, y, o, crack, t):
    """A dull stone egg on the temple floor. `crack` (0..1) runs glowing cracks over it; `o` (px) pulls its halves
    apart along a jagged seam, showing the crystals inside."""
    jag = lambda yy: x + np.sin(yy * 1.7) * 1.2
    def shell(cx):
        return (((c.x - cx) / 9.0) ** 2 + ((c.y - y) / 10.0) ** 2) <= 1
    left = shell(x - o) & (c.x < jag(c.y) - o)
    right = shell(x + o) & (c.x >= jag(c.y) + o)
    if o > 0.3:                                                     # the light inside
        core = c.disc(x, y + 1, 3 + o * 0.6)
        g.add(c.disc(x, y, 5 + o), L['violet'], 0.35)
        for j, (dx, h, w) in enumerate(((-1.5, 6, 1.6), (1.2, 7.5, 1.8), (0.0, 4.5, 1.4))):
            sh = (np.abs(c.x - x - dx) <= w * np.clip((y + 3 - c.y) / h, 0, 1) ** 0.5 + 0.2) & (c.y <= y + 3) & (c.y >= y + 3 - h)
            c.put(sh, K['violet3'] if j != 1 else K['cyan3'])
            c.put(sh & (c.x < x + dx), K['violet4'] if j != 1 else K['cyan4'])
            g.add(sh, L['violet'] if j != 1 else L['cyan'], 0.8)
        c.put(core & ~dilate(left | right), K['white'], 0.3)
    for half, sgn in ((left, -1), (right, 1)):
        hx = x + sgn * o
        c.put(outline_mask(half), K['ink'])
        c.put(half, KG['stone1'])
        c.put(half & ((c.x - hx) + (c.y - y) < 2), KG['stone2'])
        c.put(half & ((c.x - hx) + (c.y - y) < -5), KG['stone3'])
        c.put(half & ((c.x - hx) + (c.y - y) > 8), KG['stone0'])
        if o > 0.3:                                                 # the cut face: a crust of crystal
            seam = half & ~shift(half, sgn, 0)
            c.put(seam, K['violet2'])
            g.add(seam, L['violet'], 0.5)
    if crack > 0:
        ang = np.arctan2(c.y - y, c.x - x)
        rr = np.hypot((c.x - x) / 9.0, (c.y - y) / 10.0)
        lines = (left | right) & (rr <= crack) & (np.abs(np.sin(ang * 3.5 + rr * 2.5 + 0.4)) < 0.16)
        c.put(lines, K['violet3'])
        c.put(lines & (rr < crack * 0.5), K['white'])
        g.add(lines, L['violet'], 0.9)


def poder_oculto_frame(f):
    """A power, draw 4: a dull stone egg on its rune circle cracks with light, splits open on a heart of crystal and
    four cards fly out of it in a fan; then it closes again."""
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)
    ruined_temple(c, g, t)
    x, y = PO_C
    power_ring(c, g, x, y + 10, 16, 3.0, t, 0.75)
    crack = 0.0 if f < 3 else min(1.0, (f - 2) / 6.0) if f < PO_CLOSE + 2 else max(0.0, 1 - (f - PO_CLOSE - 1) / 4.0)
    if f < PO_OPEN:
        o = 0.0
    elif f < PO_CLOSE:
        o = 4.0 * ease_out(min(1.0, (f - PO_OPEN + 1) / 2.0))
    else:
        o = 4.0 * (1 - ease_in_out(min(1.0, (f - PO_CLOSE + 1) / 3.0)))
    jit = 1 if 6 <= f < PO_OPEN and f % 2 else 0
    geode(c, g, x + jit, y, o, crack, t)
    if f == PO_OPEN:
        star4(c, g, x, y, 10, core=K['white'], col=K['violet4'], edge=K['violet3'], light=L['violet'], gain=1.5)
    sparks(c, g, f, PO_OPEN, x, y, 3401, 12, (0.8, 2.2), 7, (K['violet4'], K['cyan3'], K['violet1']), L['violet'], gravity=0.1)
    fan_out(c, g, f, PO_OPEN + 1, x, y - 2, ((18, 14), (35, 7), (53, 7), (70, 14)), life=6)
    if 3 <= f <= 9:
        converge(c, g, f, x, y, 3, 7, 3403, 8, 18, (K['violet4'], K['violet2']), L['violet'])
    motes(c, g, t, 3405, 7, (4, 8, 84, 48), K['violet3'], K['cyan3'], L['violet'], gain=0.4)
    vignette(c, 0.72)
    if f in (6, 8):
        shake(c, g, 0, 1)
    return c, g


ILLUSTRATIONS = {
    'absorcion': absorcion_frame,
    'escudo_solido': escudo_solido_frame,
    'fortaleza': fortaleza_frame,
    'golpe_ferreo': golpe_ferreo_frame,
    'golpe_mortal': golpe_mortal_frame,
    'guardia_solida': guardia_solida_frame,
    'impulso': impulso_frame,
    'parada': parada_frame,
    'patada': patada_frame,
    'poder_oculto': poder_oculto_frame,
    'punio': punio_frame,
    'retribucion': retribucion_frame,
    'vision': vision_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
