"""Animated pixel-art illustrations for the warrior's one-of-a-kind cards (Domain UniqueContent; 88x64, 24 frames at 12 fps,
seamless loop). Same technique and vocabulary as her loot (docs/art-style.md): no figure, each picture is the rule drawn
whole on every loop; an enemy is its crimson sigil, her life is the crystal heart, block is blue light, Fuerza is chevrons.
  provocar                Provocar (el enemigo deja lo que iba a hacer y te ataca; 8 de escudo): her horn blares, the plan
                          over the sigil breaks into a sword and it charges into her shield, whose ward rises.
  ojo_por_ojo             Ojo por Ojo (inflige el daño que anuncia el enemigo): a crimson eye lashes out, a golden eye opens,
                          takes the lash and sends the very same one back.
  armadura_hecha_anicos   Armadura Hecha Añicos (rompe tu escudo: cada 5 es un golpe al azar): her shield cracks, bursts, and
                          each shard flies at a sigil; it is whole again as the loop closes.
  duelo_a_muerte          Duelo a Muerte (solo ese enemigo y tú se pueden golpear): a dome of light holds her sword and one
                          sigil; the arrows of the others die on it while the two trade blows.
  deuda_de_sangre         Deuda de Sangre (+3 de maná; 12 de vida si nadie muere): a drop of blood signs a contract, three mana
                          crystals leap out of it and the signature stays burning.
  forjar_en_combate       Forjar en Combate (gasta tu maná: +5 por cada uno al Ataque): her hammer strikes a blade on the
                          anvil three times; a crystal breaks into each blow and the steel glows hotter.
  verdugo_impaciente      Verdugo Impaciente (28 de daño; si no lo mata, actúa al instante): a greataxe falls on a sigil; its
                          eye flares open and it claws straight back.
  leccion_de_dolor        Lección de Dolor (tu primer Ataque iguala el último golpe que te hirió): a gash opens on her heart; the
                          gash climbs into her sword and opens again, as long, on the sigil.
  estandarte_clavado      Estandarte Clavado (20 de vida: lo atacan a él; +2 de Fuerza): her banner stands in the field, the
                          arrows stop in its cloth and chevrons rise from the sword at its foot.
  sin_armadura            Sin Armadura (el escudo que ganarías es daño): a ward grows over her empty cuirass, cracks, and its
                          pieces turn into crimson blades that fly at a sigil.
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, vignette, star4, motes, outline_mask
from mage_art import sparks
from warrior_art import shake, rising_chevrons, heater_labels
from rogue_pool_art import mana_drop, speed_lines, diamond_ring
from rogue_pool_art_3 import slash_line
from rogue_pool_art_5 import power_ring, type_glyph
from warrior_pool_art import (foe_sigil, blood_drop, splash, life_heart, sword, shield, arrow_w, gold_pulse, contact_shadow,
                              armory, dusk_field, KW, LW, KP)
from warrior_pool_art_2 import war_horn, sound_rings, greataxe, arena_night, forge_night, blood_altar
from warrior_pool_art_3 import cuirass, warhammer, impact, red_chapel, ruined_court, standing_stones
from warrior_pool_art_4 import dome, gallows_hill, ward_n
from mage_pool_art import KG, LG, lerp

CRIM = (KW['crim5'], KW['crim4'], KW['crim2'])
GOLD = (KG['gold3'], KG['gold2'], KG['gold1'])
WARM = (KW['spark2'], KW['spark1'], KG['fire2'])
BLUE = (K['cyan4'], hexc('#8fc4ff'), hexc('#2f6fd0'))
LB = np.array([0.3, 0.55, 1.0, 1])
CRIM_PAL = (KW['crim1'], KW['crim3'], KW['crim5'], K['white'])
GOLD_PAL = (KG['gold0'] if 'gold0' in KG else KG['gold1'], KG['gold2'], KG['gold3'], K['white'])


def blank():
    return Canvas(AW, AH), Canvas(AW, AH)


def flash_star(c, g, f, born, x, y, arm, cols, light, gain=1.3):
    """A four-point star that bursts on frame `born` and shrinks for three frames."""
    a = f - born
    if 0 <= a <= 3:
        star4(c, g, x, y, max(1, int(arm * (1.0, 0.7, 0.42, 0.2)[a])), core=K['white'], col=cols[0], edge=cols[1], light=light, gain=gain)


def finish(c, g, t, seed, col_a, col_b, light, n=6, gain=0.35, dark=0.72):
    motes(c, g, t, seed, n, (4, 8, 84, 48), col_a, col_b, light, gain=gain)
    vignette(c, dark)
    return c, g


# ---------------------------------------------------------------------------------------- Provocar
PV_SHOUT, PV_BREAK, PV_HIT = 2, 8, 14


def provocar_frame(f):
    t = f / FRAMES
    c, g = blank()
    arena_night(c, g, t)
    push = ease_out(min(1.0, max(0.0, (f - PV_SHOUT + 1) / 2.0))) if f < 7 else max(0.0, 1 - (f - 6) / 3.0)
    dx, dy = 1.5 * push, -1.5 * push
    war_horn(c, g, (3 + dx, 55 + dy), (14 + dx, 57 + dy), (23 + dx, 43 + dy), flare=push)
    for b in (PV_SHOUT, PV_SHOUT + 2):
        sound_rings(c, g, 26, 40, f - b, life=8, ang=-0.55, spread=0.55, step=5.5)
    # the sigil: it waits, takes the shout, charges into the shield and goes back
    if f < 11:
        sx, sy = 68.0, 21.0
    elif f <= PV_HIT:
        u = ((f - 10) / (PV_HIT - 10)) ** 2
        sx, sy = lerp(68, 49, u), lerp(21, 35, u)
    elif f <= 21:
        u = ease_in_out((f - PV_HIT) / 7.0)
        sx, sy = lerp(49, 68, u), lerp(35, 21, u)
    else:
        sx, sy = 68.0, 21.0
    jolt = 1 if f in (PV_BREAK, PV_BREAK + 2) else -1 if f == PV_BREAK + 1 else 0
    if 11 <= f <= PV_HIT:
        speed_lines(c, g, sx + 3, sy - 2, -0.8, 0.6, 1, 5001 + f, count=5, spread=5, length=(5, 10))
    foe_sigil(c, g, sx + jolt, sy, t, r=7.5, a=1.0)
    # its plan: a blue ward (it was going to cover itself) that cracks into a crimson sword
    px, py = 68, 8
    bob = round(math.sin(t * 2 * math.pi) * 0.6)
    if f < PV_BREAK or f >= 21:
        k = 1.0 if f < PV_BREAK else (f - 20) / 4.0
        gl = type_glyph(c, px, py + bob, 'skill')
        c.put(dilate(gl) & ~gl, K['ink'], k); c.put(gl, BLUE[1], k); g.add(gl, LB, 0.7 * k)
    elif f < 19:
        gl = type_glyph(c, sx if f >= 11 else px, (sy - 13) if f >= 11 else py, 'attack')
        c.put(dilate(gl) & ~gl, K['ink']); c.put(gl, KW['crim5'] if f % 4 < 2 else K['white']); g.add(gl, LW['crimson'], 1.0)
    flash_star(c, g, f, PV_BREAK, px, py, 7, (KW['crim5'], KW['crim4']), LW['crimson'])
    sparks(c, g, f, PV_BREAK, px, py, 5003, 8, (0.7, 1.8), 5, BLUE, LB, gravity=0.12)
    # her shield in front, and the block it gives
    age = f - PV_HIT
    contact_shadow(c, 39, 55, 9)
    shield(c, g, 38 - (1 if 0 <= age <= 1 else 0), 40, W=9.0, H=26.0, flash=0.7 if age == 0 else 0.0, gem_gain=1.0 + (1.0 if 0 <= age <= 3 else 0.0))
    if 0 <= age <= 7:
        k = 1 - age / 8.0
        ward_n(c, g, 38, 40, 12 + age * 1.1, a=k)
    impact(c, g, 46, 37, age, r=6, kind='crim')
    sparks(c, g, f, PV_HIT, 46, 37, 5005, 10, (0.9, 2.2), 6, CRIM, LW['crimson'], gravity=0.15)
    finish(c, g, t, 5007, KG['gold3'], K['violet3'], LG['gold'])
    if age == 0:
        shake(c, g, -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Ojo por Ojo
OO_OUT, OO_TAKE, OO_BACK, OO_HIT = 3, 7, 12, 16


def eye(c, g, x, y, open_, look, pal, light, w=13.0, gain=1.0):
    """An almond eye: ink rim, dark lids, an iris that looks towards `look` (-1..1) and a slit; open_ 0..1. pal = (dark, mid, bright)."""
    h = 0.6 + 6.4 * open_
    u = (c.x - x) / w
    lid = np.clip(1 - u * u, 0, None) * h
    m = (np.abs(u) <= 1) & (np.abs(c.y - y) <= lid)
    out = (np.abs(u) <= 1.16) & (np.abs(c.y - y) <= np.clip(1.34 - u * u, 0, None) * (h + 1.6))
    c.put(dilate(out), K['ink']); c.put(out, pal[0]); c.put(out & (c.y < y) & ~dilate(m), pal[1], 0.7)
    c.put(m, K['ink'])
    c.put(m & (np.abs(c.y - y) <= lid - 0.8), pal[1], 0.35)
    ix = x + look * 4.0
    iris = m & (np.hypot(c.x - ix, c.y - y) <= 4.6)
    c.put(iris, pal[1]); c.put(iris & (np.hypot(c.x - ix, c.y - y) <= 3.2), pal[2])
    slit = m & (np.abs(c.x - ix) <= 0.7) & (np.abs(c.y - y) <= 3.4)
    c.put(slit, K['ink'])
    c.put(m & (np.hypot(c.x - ix + 1.6, c.y - y + 1.6) < 0.8), K['white'])
    g.add(iris & ~slit, light, 0.9 * gain); g.add(dilate(m) & ~m, light, 0.5 * gain)
    for i, a in enumerate((-2.5, -2.05, -1.57, -1.09, -0.64)):        # lashes of light
        x0, y0 = x + math.cos(a) * (w * 1.02), y + math.sin(a) * (h + 3.0)
        ll = c.line(x0, y0, x0 + math.cos(a) * 3, y0 + math.sin(a) * 3)
        c.put(ll, pal[1], open_); g.add(ll, light, 0.6 * gain * open_)


def lash(c, g, u, p0, p1, bow, pal, light, tail=0.42):
    """A whip of light running from p0 to p1 (u = where its head is), bowed sideways; the same shape for the blow and its return."""
    n = 40
    for i in range(n + 1):
        v = u - tail * (1 - i / n)
        if not 0 <= v <= 1:
            continue
        k = i / n
        x, y = lerp(p0[0], p1[0], v), lerp(p0[1], p1[1], v) - math.sin(v * math.pi) * bow
        m = c.disc(x, y, 0.4 + 2.2 * k * (0.7 + 0.3 * math.sin(v * math.pi)))
        c.put(m, pal[1] if k < 0.5 else pal[2]); g.add(m, light, 0.25 + 0.35 * k)
        if k > 0.55:
            c.put(c.disc(x, y, 1.1 * k), K['white'])
    return lerp(p0[0], p1[0], min(1, u)), lerp(p0[1], p1[1], min(1, u)) - math.sin(min(1, u) * math.pi) * bow


def ojo_por_ojo_frame(f):
    t = f / FRAMES
    c, g = blank()
    standing_stones(c, g, t)
    foe, her = (66.0, 21.0), (22.0, 42.0)
    crim = (KW['crim1'], KW['crim3'], KW['crim5'])
    gold = (KG['gold1'], KG['gold2'], KG['gold3'])
    hurt = f - OO_HIT
    foe_open = 1.0 if f < OO_HIT or f > 21 else (0.15, 0.3, 0.45, 0.65, 0.85, 1.0)[min(5, hurt)]
    her_open = 0.12 if f < 5 or f > 21 else 0.12 + 0.88 * ease_out(min(1.0, (f - 4) / 3.0)) if f < 18 else 0.12 + 0.88 * (22 - f) / 5.0
    eye(c, g, foe[0] + (1 if hurt in (0, 2) else 0), foe[1], foe_open, -0.6, crim, LW['crimson'], w=14.0, gain=1.0 + (0.8 if f in (1, 2) else 0.0))
    eye(c, g, her[0], her[1], her_open, 0.7, gold, LG['gold'], w=14.0, gain=0.5 + 0.9 * her_open + (1.2 if f in (OO_BACK - 1, OO_BACK) else 0))
    if OO_OUT <= f <= OO_TAKE:
        lash(c, g, (f - OO_OUT + 1) / (OO_TAKE - OO_OUT + 1), (foe[0] - 9, foe[1] + 4), (her[0] + 9, her[1] - 3), 9, CRIM_PAL, LW['crimson'])
    if OO_BACK <= f <= OO_HIT:
        lash(c, g, (f - OO_BACK + 1) / (OO_HIT - OO_BACK + 1), (her[0] + 9, her[1] - 3), (foe[0] - 9, foe[1] + 4), 9, GOLD_PAL, LG['gold'])
    if OO_TAKE < f < OO_BACK:                                         # she keeps it a moment: a ring closing on the iris
        r = 13 - (f - OO_TAKE) * 2.4
        ring = np.abs(np.hypot((c.x - her[0] - 3), (c.y - her[1])) - r) < 0.7
        c.put(ring, KG['gold3']); g.add(ring, LG['gold'], 0.9)
    flash_star(c, g, f, OO_TAKE, her[0] + 5, her[1] - 2, 8, (KW['crim5'], KW['crim4']), LW['crimson'])
    flash_star(c, g, f, OO_HIT, foe[0] - 5, foe[1] + 1, 12, (KG['gold3'], KG['gold2']), LG['gold'], 1.5)
    sparks(c, g, f, OO_HIT, foe[0] - 5, foe[1] + 1, 5011, 14, (0.9, 2.4), 6, GOLD, LG['gold'], gravity=0.12)
    finish(c, g, t, 5013, KG['gold3'], KW['crim4'], LG['gold'])
    if hurt == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Armadura Hecha Añicos
AA_C = (27.0, 33.0)
AA_BURST = 7
AA_FOES = ((69.0, 16.0), (71.0, 45.0))
AA_SHARDS = [  # angle it leaves at, distance it is thrown, which sigil, hit frame, size
    (-0.95, 13, 0, 12, 3.4), (-0.35, 16, 0, 14, 2.8), (0.25, 15, 1, 13, 3.4), (0.8, 13, 1, 15, 2.8), (2.4, 11, 0, 16, 2.6), (3.6, 11, 1, 17, 2.6)]


def shard(c, g, x, y, ang, s, steel=True, a=1.0):
    ux, uy = math.cos(ang), math.sin(ang)
    pts = [(x + ux * s * 1.9, y + uy * s * 1.9), (x - uy * s * 0.9, y + ux * s * 0.9), (x - ux * s * 1.2, y - uy * s * 1.2), (x + uy * s * 0.7, y - ux * s * 0.7)]
    m = c.poly(pts)
    c.put(dilate(m) & ~m, K['ink'], a)
    c.put(m, K['steel2'] if steel else KW['crim3'], a)
    c.put(m & ((c.x - x) * -uy + (c.y - y) * ux < 0), K['steel4'] if steel else KW['crim5'], a)
    g.add(dilate(m) & ~m, L['cyan'] if steel else LW['crimson'], 0.55 * a)


def armadura_hecha_anicos_frame(f):
    t = f / FRAMES
    c, g = blank()
    armory(c, g, t)
    hits = [[s[3] for s in AA_SHARDS if s[2] == k] for k in (0, 1)]
    for k, (x, y) in enumerate(AA_FOES):
        past = [f - h for h in hits[k] if 0 <= f - h <= 6]
        foe_sigil(c, g, x, y, t + k * 0.4, r=7.0, hit=min(past) if past else -99)
    x, y = AA_C
    contact_shadow(c, x, 54, 10)
    if f < AA_BURST or f >= 19:
        a = 1.0 if f < AA_BURST else (f - 18) / 5.0
        tr = (1 if f % 2 else -1) if 4 <= f < AA_BURST else 0
        layer, lg = blank()
        shield(layer, lg, x + tr, y, W=12.0, H=34.0, gem_gain=1.0)
        if 2 <= f < AA_BURST:                                         # cracks running out of the gem
            n = f - 1
            body = erode(layer.mask())
            for i, (ang, *_rest) in enumerate(AA_SHARDS):
                p = (x + tr, y - 3)
                for j in range(min(n, 5)):
                    q = (p[0] + math.cos(ang + (0.5 if j % 2 else -0.5)) * 4.2, p[1] + math.sin(ang + (0.5 if j % 2 else -0.5)) * 4.2)
                    cr = layer.line(p[0], p[1], q[0], q[1]) & body
                    layer.put(cr, K['cyan4']); lg.add(cr, L['cyan'], 0.9)
                    p = q
        m = layer.mask() & (c.B < a)
        c.px[m] = layer.px[m]; g.px[..., :3] += lg.px[..., :3] * a
    if AA_BURST <= f <= AA_BURST + 1:
        big = c.disc(x, y, 15 - (f - AA_BURST) * 5)
        c.put(big, K['cyan4'] if f == AA_BURST else K['cyan2'], 0.75); g.add(big, L['cyan'], 0.9)
    flash_star(c, g, f, AA_BURST, x, y - 2, 17, (K['cyan4'], K['cyan2']), L['cyan'], 1.6)
    for i, (ang, dist, k, hit, s) in enumerate(AA_SHARDS):
        hang = hit - 4
        ox, oy = x + math.cos(ang) * dist, y + math.sin(ang) * dist * 1.1
        tx, ty = AA_FOES[k][0] - 3, AA_FOES[k][1] + (i % 3 - 1) * 2
        if AA_BURST <= f < hang:                                      # thrown out, turning towards its target
            u = ease_out((f - AA_BURST + 1) / max(1, hang - AA_BURST))
            to = math.atan2(ty - oy, tx - ox)
            shard(c, g, lerp(x, ox, u), lerp(y, oy, u), lerp(ang + 2.5, to, u), s)
        elif hang <= f < hit:
            u = ((f - hang + 1) / (hit - hang)) ** 1.6
            to = math.atan2(ty - oy, tx - ox)
            px, py = lerp(ox, tx, u), lerp(oy, ty, u)
            speed_lines(c, g, px, py, math.cos(to), math.sin(to), 1, 5021 + i + f, count=3, spread=3, length=(4, 9))
            shard(c, g, px, py, to, s)
        flash_star(c, g, f, hit, tx, ty, 7, (K['cyan4'], K['cyan2']), L['cyan'])
        sparks(c, g, f, hit, tx, ty, 5023 + i, 6, (0.7, 1.8), 4, (K['steel4'], K['cyan3'], K['cyan1']), L['cyan'], gravity=0.15)
    if 9 <= f < 19:                                                    # the place it left: a faint outline
        lab = heater_labels(c, x, y, W=12.0, H=34.0)
        edge = outline_mask(lab > 0) if hasattr(lab, 'shape') else c.disc(x, y, 0)
        c.put(edge, K['cyan1'], 0.45); g.add(edge, L['cyan'], 0.12)
    finish(c, g, t, 5029, K['cyan3'], K['violet3'], L['cyan'])
    if f == AA_BURST:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Duelo a Muerte
DM_IN, DM_FOE = (31.0, 42.0), (57.0, 34.0)
DM_CUT, DM_ANSWER = 5, 15
DM_ARROWS = ((8, 0.72, 0), (13, 2.45, 1), (19, 1.15, 2))              # frame it hits, angle on the dome (y up), slot


def duelo_a_muerte_frame(f):
    t = f / FRAMES
    c, g = blank()
    arena_night(c, g, t)
    cx, base, rx, ry = 44, 55, 34, 45
    power_ring(c, g, cx, base - 1, rx - 1, 5.5, t, 0.45, col=KG['gold1'], light=LG['gold'])
    hit, back = f - DM_CUT, f - DM_ANSWER
    lunge = 0.0
    if DM_ANSWER - 2 <= f <= DM_ANSWER + 4:
        lunge = {-2: -0.25, -1: 0.35, 0: 1.0, 1: 0.8, 2: 0.5, 3: 0.25, 4: 0.1}[back]
    foe_sigil(c, g, DM_FOE[0] - lunge * 11, DM_FOE[1] + lunge * 4, t, r=8.5, hit=hit if 0 <= hit <= 7 else -99)
    # her sword: up, down across the sigil, up again; then it parries the answer
    if f <= 2:
        ang = -1.35 - 0.25 * f / 2
    elif f <= DM_CUT:
        ang = lerp(-1.6, -0.12, ((f - 2) / (DM_CUT - 2)) ** 2)
    elif f <= 11:
        ang = lerp(-0.12, -1.05, ease_in_out((f - DM_CUT) / 6.0))
    elif f <= DM_ANSWER + 2:
        ang = -1.05 - (0.12 if back in (0, 1) else 0.0)
    else:
        ang = lerp(-1.05, -1.35, (f - DM_ANSWER - 2) / 6.0)
    gx, gy = DM_IN[0] - (2 if back in (0, 1) else 0), DM_IN[1]
    if 3 <= f <= DM_CUT:
        for k in range(1, 4):
            sword(c, g, gx, gy, ang - k * 0.2, t, s=0.8, ghost=(K['cyan2'], 0.42 - k * 0.1, L['cyan']))
    sword(c, g, gx, gy, ang, t, s=0.8)
    impact(c, g, DM_FOE[0] - 3, DM_FOE[1], hit, r=6, kind='cyan')
    impact(c, g, gx + 11, gy - 9, back, r=6, kind='crim')
    sparks(c, g, f, DM_CUT, DM_FOE[0] - 3, DM_FOE[1], 5031, 10, (0.8, 2.2), 5, (K['white'], K['cyan3'], K['cyan1']), L['cyan'], gravity=0.12)
    sparks(c, g, f, DM_ANSWER, gx + 11, gy - 9, 5033, 10, (0.8, 2.2), 5, WARM, L['warm'], gravity=0.12)
    near = min(((f - a[0]) % FRAMES, a[1]) for a in DM_ARROWS)
    dome(c, g, cx, base, rx, ry, t, a=0.62, ripple=(near[1], near[0]) if near[0] <= 6 else None)
    for b, a, i in DM_ARROWS:                                         # the others: their arrows die on the light
        age = (f - b) % FRAMES
        ex, ey = cx + math.cos(a) * rx, base - math.sin(a) * ry
        ang2 = math.atan2(base - 20 - ey, cx - ex)
        if age >= FRAMES - 4:
            u = (age - (FRAMES - 4) + 1) / 4.0
            d = (1 - u) * 22
            arrow_w(c, g, ex - math.cos(ang2) * d, ey - math.sin(ang2) * d, ang2)
        elif age <= 4:
            arrow_w(c, g, ex - math.cos(ang2) * age * 2.2 + age * (0.6 if a < 1.57 else -0.6), ey - age * 1.0 + age * age * 0.9, ang2 + (0.35 if a < 1.57 else -0.35) * age, a=1 - age / 5.0)
        if age <= 2:
            star4(c, g, ex, ey, 5 - age * 2, core=K['white'], col=BLUE[1], edge=BLUE[2], light=LB, gain=1.3)
    finish(c, g, t, 5035, KG['gold3'], K['cyan3'], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Deuda de Sangre
DS_DROP, DS_SIGN = 1, 6
DS_OUT = (9, 11, 13)


def deuda_de_sangre_frame(f):
    t = f / FRAMES
    c, g = blank()
    blood_altar(c, g, t)
    x0, y0, x1, y1 = 29, 13, 59, 50
    pulse = 0.5 + 0.5 * math.sin(t * 4 * math.pi)
    sheet = c.rect(x0, y0 + 2, x1, y1 - 2)
    for xx in range(x0, x1 + 1):                                      # a torn lower edge
        sheet[y1 - 2 - (0, 1, 0, 2, 1, 0, 1)[xx % 7]:y1 - 1, xx] = False
    c.put(shift(dilate(sheet), 1, 2), K['ink'], 0.7)
    c.put(dilate(sheet) & ~sheet, K['ink'])
    c.put(sheet, hexc('#a08a66')); c.put(sheet & (c.x < x0 + 12), hexc('#bfa980')); c.put(sheet & (c.x > x1 - 5), hexc('#7c6748'))
    for yy, w in ((20, 20), (23, 23), (26, 18), (29, 22)):              # its small print
        for xx in range(x0 + 4, x0 + 4 + w, 1):
            if (xx * 7 + yy * 3) % 5:
                c.put(c.rect(xx, yy, xx, yy), hexc('#5a4630'))
    for yy in (y0, y1):                                               # the rollers
        roll = c.rect(x0 - 3, yy, x1 + 3, yy + 2)
        c.put(dilate(roll) & ~roll, K['ink']); c.put(roll, KP['oak2']); c.put(c.rect(x0 - 3, yy, x1 + 3, yy), KP['oak3'] if 'oak3' in KP else KG['wood1'])
        for xx in (x0 - 4, x1 + 4):
            c.put(c.rect(xx, yy, xx, yy + 2), KG['gold2'])
    # the drop that signs it, and the signature that burns until the loop ends
    sx, sy = 44, 41
    line = c.rect(x0 + 5, 44, x1 - 5, 44); c.put(line, hexc('#5a4630'))
    if f <= DS_SIGN:
        a = f - DS_DROP
        if a < 2:
            blood_drop(c, g, sx, 3 + max(0, a) * 1.0, s=1.0 + 0.2 * max(0, a))
        else:
            u = (a - 1) / (DS_SIGN - DS_DROP - 1)
            blood_drop(c, g, sx, lerp(5, sy, u * u), s=1.3, stretch=1.5)
    if f >= DS_SIGN:
        grow = min(1.0, (f - DS_SIGN + 1) / 3.0); k = 1.0 if f < 20 else (24 - f) / 5.0
        pts = [(-11, 1), (-8, -4), (-6, 2), (-3, -3), (-1, 2), (2, -5), (4, 2), (7, -2), (11, 1)]
        n = max(1, int(round(grow * (len(pts) - 1))))
        sig = np.zeros((AH, AW), bool)
        for (ax, ay), (bx, by) in zip(pts[:n], pts[1:n + 1]):
            sig |= c.line(sx + ax, sy + ay, sx + bx, sy + by)
        c.put(dilate(sig) & sheet, KW['crim2'], 0.8 * k); c.put(sig, KW['crim4'] if pulse < 0.6 else KW['crim5'], k)
        g.add(sig, LW['crimson'], (0.7 + 0.6 * pulse) * k)
    splash(c, g, f, DS_SIGN, sx, sy, seed=5041, count=8)
    # +3 de maná: the crystals leap out of the paper
    for i, b in enumerate(DS_OUT):
        a = f - b
        tx = (17, 44, 71)[i]
        if 0 <= a <= 9:
            u = ease_out(min(1.0, (a + 1) / 5.0))
            x, y = lerp(44, tx, u), lerp(33, 24 if i == 1 else 30, u) - math.sin(u * math.pi) * 10
            k = 1.0 if a <= 6 else 1 - (a - 6) / 4.0
            if k > 0.45:
                mana_drop(c, g, x, y - a * 0.4, size=1.7, gain=1.0 + (0.8 if a <= 1 else 0))
            if a in (4, 5):
                star4(c, g, x, y - 7, 4 if a == 4 else 2, core=K['white'], col=BLUE[0], edge=BLUE[1], light=LB)
        flash_star(c, g, f, b, 44, 33, 7, (BLUE[0], BLUE[1]), LB)
    finish(c, g, t, 5043, KW['crim4'], K['violet3'], LW['crimson'])
    return c, g


# ---------------------------------------------------------------------------------------- Forjar en Combate
FC_HITS = (4, 11, 18)
FC_AT = (41.0, 40.0)


def forjar_en_combate_frame(f):
    t = f / FRAMES
    c, g = blank()
    forge_night(c, g, t)
    done = sum(1 for h in FC_HITS if f >= h)
    heat = {0: 0.0, 1: 0.4, 2: 0.7, 3: 1.0}[done]
    if f >= 21:
        heat = 1.0 - (f - 20) / 4.0
    # the anvil, big and close
    top = c.rect(20, 43, 62, 47) | c.poly([(20, 43), (9, 44), (20, 48)])
    neck = c.poly([(30, 48), (54, 48), (50, 53), (34, 53)]); foot = c.poly([(28, 57), (32, 53), (52, 53), (57, 57)])
    an = top | neck | foot
    c.put(dilate(an) & ~an, K['ink']); c.put(an, K['steel0']); c.put(c.rect(20, 43, 62, 43), K['steel2']); c.put(neck | foot, hexc('#2b3048'))
    c.put(foot & (c.y < 54.2), K['steel0'])
    bx, by = 17.0, 40.5
    sword(c, g, bx, by, 0.0, t, s=1.0, rune_gain=1.0 + heat, blade=36.0)
    if heat > 0:                                                      # the steel takes the heat from the blow outwards
        blade = c.rect(int(bx) + 3, int(by) - 2, int(bx) + 35, int(by) + 1)
        d = np.abs(c.x - FC_AT[0])
        hot = blade & (d < 6 + 14 * heat)
        c.put(hot, KG['fire2'], 0.8 * heat); c.put(hot & (d < 4 + 9 * heat), KG['fire3'], 0.9 * heat); c.put(hot & (d < 2 + 4 * heat), KG['fire5'], heat)
        g.add(hot, LG['fire'], 0.9 * heat)
    # the hammer: raised, down on each hit, a small bounce
    age = min((f - h) % FRAMES for h in FC_HITS); nxt = min((h - f) % FRAMES for h in FC_HITS)
    if age == 0:
        ang = math.pi + 0.02
    elif nxt <= 2:
        ang = math.pi + (0.85 if nxt == 2 else 0.4)
    else:
        ang = math.pi + 0.98 * ease_out(min(1.0, age / 4.0))
    warhammer(c, g, 74.0, 35.0, ang, s=0.92, glow=0.4 if age == 0 else 0.0)
    if nxt == 1:
        speed_lines(c, g, 45, 26, -0.4, 0.9, 1, 5051 + f, count=4, spread=6, length=(5, 9))
    for i, h in enumerate(FC_HITS):
        a = f - h
        impact(c, g, FC_AT[0], FC_AT[1] - 2, a, r=6 + i, kind='warm')
        sparks(c, g, f, h, FC_AT[0], FC_AT[1] - 2, 5053 + i, 14, (1.0, 2.8), 6, WARM, L['warm'], gravity=0.22, spread=(0.2, math.pi - 0.2))
        rising_chevrons(c, g, f, 22 + i * 3, 34, h + 1, 6, KW['crim5'], LW['crimson'], count=1 + i)
    # her mana: a crystal breaks into every blow
    for i in range(3):
        x, y = 8 + i * 8, 11
        spent = f >= FC_HITS[i] - 1 and f < 22
        if not spent:
            k = 1.0 if f < 22 else (f - 21) / 3.0
            if k > 0.4:
                mana_drop(c, g, x, y + math.sin(t * 2 * math.pi + i) * 0.6, size=1.3)
        else:
            m = (np.abs(c.x - x) / 2.6 + np.abs(c.y - y) / 4.2 <= 1)
            c.put(m & ~erode(m), BLUE[2], 0.7)
        a = f - (FC_HITS[i] - 2)
        if 0 <= a <= 2:                                               # its light goes into the steel
            u = (a + 1) / 3.0
            px, py = lerp(x, FC_AT[0], u), lerp(y, FC_AT[1] - 2, u)
            m = c.disc(px, py, 1.6); c.put(m, BLUE[0]); g.add(c.disc(px, py, 2.6), LB, 1.0)
    finish(c, g, t, 5059, KG['fire3'], K['violet3'], LG['ember'])
    if age == 0:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Verdugo Impaciente
VI_HIT, VI_WAKE, VI_CLAW = 6, 11, 14


def verdugo_impaciente_frame(f):
    t = f / FRAMES
    c, g = blank()
    gallows_hill(c, g, t, 0.0)
    sx, sy = 59.0, 38.0
    age, claw = f - VI_HIT, f - VI_CLAW
    rush = {-1: -0.3, 0: 1.0, 1: 0.85, 2: 0.55, 3: 0.3, 4: 0.12}.get(claw, 0.0)
    ex, ey = sx - rush * 10, sy + rush * 2
    if f >= VI_WAKE and f <= 20:                                      # it did not die: it swells with rage
        k = min(1.0, (f - VI_WAKE + 1) / 3.0) * (1 if f <= 17 else (21 - f) / 4.0)
        halo_ = c.disc(ex, ey, 13) & ~c.disc(ex, ey, 9)
        c.put(halo_, KW['crim2'], 0.45 * k); g.add(c.disc(ex, ey, 13), LW['crimson'], 0.45 * k)
    foe_sigil(c, g, ex, ey, t, r=9.0, hit=age if 0 <= age <= 8 else -99, a=1.0)
    if VI_WAKE <= f <= 19:
        o = min(1.0, (f - VI_WAKE + 1) / 2.0) if f <= 17 else (20 - f) / 3.0
        m = (np.abs(c.x - ex) / 5.5) ** 2 + (np.abs(c.y - ey) / (0.4 + 3.4 * o)) ** 2 <= 1
        c.put(dilate(m) & ~m, KW['crim1']); c.put(m, KW['crim5']); c.put(m & (np.abs(c.x - ex + 1.5) < 1.0), K['ink'])
        g.add(m, LW['crimson'], 1.2)
    # the axe: raised at the left, it falls on the sigil and stays bitten in it until the sigil throws it off
    if f <= 2:
        ang = -1.75 - 0.2 * f / 2
    elif f <= VI_HIT:
        ang = lerp(-1.95, -0.2, ((f - 2) / (VI_HIT - 2)) ** 2)
    elif f <= VI_WAKE + 1:
        ang = -0.2
    elif f <= 21:
        ang = lerp(-0.2, -1.75, ease_out((f - VI_WAKE - 1) / 9.0))
    else:
        ang = -1.75
    if 4 <= f <= VI_HIT:
        for k in range(1, 5):
            a2 = ang - k * 0.17
            x2, y2 = 22 + math.cos(a2) * 34, 48 + math.sin(a2) * 34
            m = c.disc(x2, y2, 4.6 - k * 0.7); c.put(m, KW['crim4'], 0.5 - k * 0.09); g.add(m, LW['crimson'], 0.5 - k * 0.1)
    greataxe(c, g, 22, 48, ang, t, s=1.05, fury=0.6)
    impact(c, g, sx - 4, sy - 2, age, r=9, kind='crim', gain=1.6)
    sparks(c, g, f, VI_HIT, sx - 4, sy - 2, 5061, 16, (1.0, 2.8), 7, CRIM, LW['crimson'], gravity=0.16)
    if 0 <= claw <= 4:                                                # three claw marks straight back at her
        k = 1 - claw / 5.0
        for i in range(3):
            slash_line(c, g, 27 + i * 6, 36 + (i - 1) * 1.5, 2.05, 12 - claw, 1.7 * k + 0.2, CRIM_PAL, LW['crimson'], a=k)
    finish(c, g, t, 5063, KW['crim4'], K['violet3'], LW['crimson'])
    if age == 0 or claw == 0:
        shake(c, g, 1 if age == 0 else -1, 1 if age == 0 else 0)
    return c, g


# ---------------------------------------------------------------------------------------- Lección de Dolor
LD_HURT, LD_LEARN, LD_CUT = 3, 8, 15


def leccion_de_dolor_frame(f):
    t = f / FRAMES
    c, g = blank()
    ruined_court(c, g, t)
    hx, hy, sx, sy = 19.0, 35.0, 69.0, 25.0
    hurt, cut = f - LD_HURT, f - LD_CUT
    power_ring(c, g, hx + 1, 50, 15, 4.5, t, 0.85, col=KW['crim4'], light=LW['crimson'])
    life_heart(c, g, hx, hy, s=1.55, fill=0.85 if f < LD_HURT or f > 21 else 0.6 + 0.012 * max(0, f - LD_HURT), flash=0.8 if hurt == 0 else 0.0,
               beat=0.5 * max(0.0, math.sin(t * 4 * math.pi)))
    if 0 <= hurt <= 3:                                                # the blow
        slash_line(c, g, hx, hy, -0.75, 15, 2.6 - hurt * 0.6, CRIM_PAL, LW['crimson'], a=1 - hurt / 4.0)
    if hurt >= 1 and f <= 22:                                         # and the scar it leaves, that she will not forget
        k = 1.0 if f < LD_CUT else (23 - f) / 8.0
        scar = c.line(hx - 6, hy + 5, hx + 6, hy - 6)
        c.put(dilate(scar), KW['crim1'], k); c.put(scar, KG['gold3'] if f >= LD_LEARN else KW['crim5'], k)
        g.add(scar, LG['gold'] if f >= LD_LEARN else LW['crimson'], 1.2 * k)
    # the scar climbs into the sword
    if LD_LEARN <= f <= LD_LEARN + 4:
        gold_pulse(c, g, hx + 6, hy - 6, 42, 41, (f - LD_LEARN + 1) / 5.0, trail=0.6)
    gx, gy = 42.0, 45.0
    if f < 12:
        ang = -1.25
    elif f < LD_CUT - 1:
        ang = -1.25 - 0.35 * (f - 11) / 2
    elif f <= LD_CUT:
        ang = -1.0 if f < LD_CUT else -0.62
    elif f <= 21:
        ang = lerp(-0.62, -1.25, ease_in_out((f - LD_CUT) / 6.0))
    else:
        ang = -1.25
    lit = LD_LEARN + 4 <= f <= LD_CUT + 2
    sword(c, g, gx, gy, ang, t, s=0.78, rune_gain=2.0 if lit else 1.0, fury=0.8 if lit else 0.0)
    if f == LD_LEARN + 5:
        star4(c, g, gx + 8, gy - 22, 6, core=K['white'], col=KG['gold3'], edge=KG['gold2'], light=LG['gold'], gain=1.4)
    foe_sigil(c, g, sx, sy, t, r=8.0, hit=cut if 0 <= cut <= 8 else -99)
    if 0 <= cut <= 4:                                                 # the same gash, as long as the one she took
        slash_line(c, g, sx, sy, -0.75, 15, 2.9 - cut * 0.55, GOLD_PAL, LG['gold'], a=1 - cut / 5.0)
    flash_star(c, g, f, LD_HURT, hx, hy, 9, (KW['crim5'], KW['crim4']), LW['crimson'])
    flash_star(c, g, f, LD_CUT, sx, sy, 11, (KG['gold3'], KG['gold2']), LG['gold'], 1.5)
    sparks(c, g, f, LD_HURT, hx, hy, 5071, 9, (0.8, 2.0), 5, CRIM, LW['crimson'], gravity=0.18)
    sparks(c, g, f, LD_CUT, sx, sy, 5073, 13, (0.9, 2.4), 6, GOLD, LG['gold'], gravity=0.14)
    finish(c, g, t, 5075, KW['crim4'], KG['gold3'], LW['crimson'])
    if hurt == 0 or cut == 0:
        shake(c, g, -1 if hurt == 0 else 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Estandarte Clavado
EC_ARROWS = ((5, 20.0), (11, 28.0), (17, 14.0))                        # hit frame, height on the cloth


def estandarte_clavado_frame(f):
    t = f / FRAMES
    c, g = blank()
    dusk_field(c, g, t)
    x, base = 33, 56
    mound = ((c.x - x - 1) / 17.0) ** 2 + ((c.y - base - 1) / 5.0) ** 2 <= 1
    c.put(dilate(mound) & ~mound & (c.y < base), K['ink']); c.put(mound, hexc('#1c2233')); c.put(mound & ~shift(mound, 0, 1), hexc('#39435c'))
    power_ring(c, g, x + 1, base - 1, 18, 5, t, 0.9, col=KG['gold2'], light=LG['gold'])
    age = min((f - b) % FRAMES for b, _ in EC_ARROWS)
    jolt = {0: -1, 1: 1, 2: 0}.get(age, 0)
    pole = c.rect(x, 5, x + 1, base - 2)
    c.put(dilate(pole) & ~pole, K['ink']); c.put(pole, KP['oak2']); c.put(c.rect(x, 5, x, base - 2), KG['wood1'] if 'wood1' in KG else KP['oak1'])
    tip = c.poly([(x + 0.5, -1), (x + 3, 4), (x + 1, 7), (x - 2, 4)])
    c.put(dilate(tip) & ~tip, K['ink']); c.put(tip, KG['gold2']); c.put(tip & (c.x < x + 1), KG['gold3']); g.add(tip, LG['gold'], 0.3)
    cloth = np.zeros((AH, AW), bool); shade = np.zeros((AH, AW), int)
    for xx in range(x + 2, x + 34):                                   # the cloth, blown to the right in two waves
        k = (xx - x - 2) / 31.0
        wv = math.sin((k * 1.6 - t * 2) * 2 * math.pi) * 2.6 * k + jolt * (1 - abs(k - 0.6))
        y0, y1 = 8 + wv, 34 + wv
        cut = max(0, xx - (x + 24)) * 1.05
        for yy in range(int(round(y0)), int(round(y1)) + 1):
            if 0 <= yy < AH and not (cut > 0 and abs(yy - (y0 + y1) / 2) < cut):
                cloth[yy, xx] = True
        slope = math.cos((k * 1.6 - t * 2) * 2 * math.pi) * k
        shade[:, xx] = 2 if slope > 0.35 else 0 if slope < -0.35 else 1
    c.put(dilate(cloth) & ~cloth & (c.x > x + 1), K['ink'])
    c.put(cloth, KW['crim3']); c.put(cloth & (shade == 2), KW['crim4']); c.put(cloth & (shade == 0), KW['crim2'])
    c.put(cloth & ~shift(cloth, 0, 1), KG['gold2']); c.put(cloth & ~shift(cloth, 0, -1), KG['gold1'])
    k0 = 11 / 31.0
    ey = 21 + math.sin((k0 * 1.6 - t * 2) * 2 * math.pi) * 2.6 * k0
    cx = x + 13
    dev = cloth & (((np.abs(c.x - cx) < 1.1) & (np.abs(c.y - ey) < 9)) | ((np.abs(c.y - ey + 4) < 1.0) & (np.abs(c.x - cx) < 5)))
    c.put(dilate(dev) & cloth & ~dev, KW['crim1']); c.put(dev, KG['gold3']); g.add(dev, LG['gold'], 0.45 + (0.8 if age <= 2 else 0.0))
    for i, (b, hy) in enumerate(EC_ARROWS):                           # the arrows meant for her
        a = (f - b) % FRAMES
        hx = x + 20 + (i % 2) * 4
        ang = math.pi - 0.12 + 0.12 * i
        if a >= FRAMES - 4:
            d = (FRAMES - a) * 9.0
            px, py = hx - math.cos(ang) * d, hy - math.sin(ang) * d
            speed_lines(c, g, px, py, math.cos(ang), math.sin(ang), 1, 5081 + f, count=2, spread=2, length=(5, 9))
            arrow_w(c, g, px, py, ang)
        elif a <= 8:
            arrow_w(c, g, hx - 1, hy + math.sin(a * 2.0) * max(0, 2 - a) * 0.8, ang, a=1.0 if a <= 5 else 1 - (a - 5) / 4.0)
        flash_star(c, g, f if f >= b else -9, b, hx, hy, 7, (KW['crim5'], KW['crim4']), LW['crimson'])
        sparks(c, g, f, b, hx, hy, 5083 + i, 7, (0.6, 1.7), 5, CRIM, LW['crimson'], gravity=0.16)
    sword(c, g, 13, 44, math.pi / 2, t, s=0.55, blade=24.0, rune_gain=1.5)     # her sword at its foot takes its strength
    for b in (1, 13):
        rising_chevrons(c, g, f, 13, 30, b, 9, KW['crim5'], LW['crimson'], count=2, gain=1.2)
    finish(c, g, t, 5089, KG['gold3'], KW['crim4'], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Sin Armadura
SA_GROW, SA_CRACK = 1, 8
SA_BLADES = ((11, -9.0), (13, 0.0), (15, 9.0))                          # hit frame, where each leaves the ward


def sin_armadura_frame(f):
    t = f / FRAMES
    c, g = blank()
    red_chapel(c, g, t)
    cx, cy = 25.0, 31.0
    sx, sy = 70.0, 29.0
    power_ring(c, g, cx, 54, 17, 4.5, t, 0.9, col=KW['crim4'], light=LW['crimson'])
    cuirass(c, g, cx, cy, t=t)
    # the ward she would have gained: it grows, cracks and turns to crimson
    if f < SA_CRACK + 2:
        k = ease_out(min(1.0, f / 5.0))
        red = f >= SA_CRACK
        if red:
            ring = diamond_ring(c, cx, cy - 2, 18 + (f - SA_CRACK) * 3, w=1.0)
            c.put(ring, KW['crim5'], 1 - (f - SA_CRACK) * 0.4); g.add(ring, LW['crimson'], 1.2)
        elif f > 0:
            ward_n(c, g, cx, cy - 2, 7 + 11 * k, a=min(1.0, 0.2 + k * 0.8))
        if 4 <= f:
            for i, (ang, n) in enumerate(((-0.6, 3), (0.5, 3), (2.5, 3), (3.9, 3))):
                p = (cx + math.cos(ang) * 17, cy - 2 + math.sin(ang) * 14)
                for j in range(min(n, f - 3)):
                    q = (p[0] - math.cos(ang + (0.6 if j % 2 else -0.6)) * 4, p[1] - math.sin(ang + (0.6 if j % 2 else -0.6)) * 4)
                    cr = c.line(p[0], p[1], q[0], q[1]); c.put(cr, KW['crim5']); g.add(cr, LW['crimson'], 1.0)
                    p = q
    flash_star(c, g, f, SA_CRACK, cx, cy - 2, 16, (KW['crim5'], KW['crim4']), LW['crimson'], 1.6)
    sparks(c, g, f, SA_CRACK, cx, cy - 2, 5091, 16, (0.9, 2.4), 6, (BLUE[0], KW['crim5'], KW['crim3']), LW['crimson'], gravity=0.08)
    past = [f - h for h, _ in SA_BLADES if 0 <= f - h <= 7]
    foe_sigil(c, g, sx, sy, t, r=8.5, hit=min(past) if past else -99)
    for i, (h, oy) in enumerate(SA_BLADES):
        x0, y0 = cx + 15, cy - 2 + oy * 1.5
        tx, ty = sx - 4, sy + oy * 0.4
        ang = math.atan2(ty - y0, tx - x0)
        if SA_CRACK <= f < h:
            hang = h - 3
            u = 0.0 if f < hang else ((f - hang + 1) / 3.0) ** 1.5
            px, py = lerp(x0, tx, u), lerp(y0, ty, u)
            if u > 0:
                speed_lines(c, g, px, py, math.cos(ang), math.sin(ang), 1, 5093 + f + i, count=4, spread=4, length=(5, 10))
            shard(c, g, px, py, ang, 4.4, steel=False)
        flash_star(c, g, f, h, tx, ty, 9, (KW['crim5'], KW['crim4']), LW['crimson'])
        sparks(c, g, f, h, tx, ty, 5095 + i, 7, (0.8, 2.0), 5, CRIM, LW['crimson'], gravity=0.14)
    finish(c, g, t, 5099, KW['crim4'], BLUE[1], LW['crimson'])
    if f in (SA_CRACK, SA_BLADES[-1][0]):
        shake(c, g, 1, 0)
    return c, g


ILLUSTRATIONS = {
    'provocar': provocar_frame, 'ojo_por_ojo': ojo_por_ojo_frame, 'armadura_hecha_anicos': armadura_hecha_anicos_frame,
    'duelo_a_muerte': duelo_a_muerte_frame, 'deuda_de_sangre': deuda_de_sangre_frame, 'forjar_en_combate': forjar_en_combate_frame,
    'verdugo_impaciente': verdugo_impaciente_frame, 'leccion_de_dolor': leccion_de_dolor_frame, 'estandarte_clavado': estandarte_clavado_frame,
    'sin_armadura': sin_armadura_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
