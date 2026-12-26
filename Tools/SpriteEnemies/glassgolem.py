"""Gólem de Vidrio: blown glass with the furnace still inside. It bends, it rings, and it breaks only as fast as it wants."""
from kit import *
GLASS = ramp('0b1f2c', '12384a', '1d5a6b', '33868f', '66bdb8', 'b2ebdc', 'f6fffb'); CORE = FIRE; IRON = ramp('17121c', '3a2c34', '6d5148', 'a8826a', 'dcbf98')
PALETTE = GLASS + IRON
BASE = dict(x=0, y=0, body=(0, -37, 17.5, 19), head=(-5, -64, 10.5, 9.5), armF=[(-14, -46), (-25, -42), (-30, -31), (-31, -20)], armB=[(14, -46), (23, -42), (27, -32), (28, -22)], legF=[(-7, -20), (-9, -10), (-10, -5)], legB=[(8, -20), (10, -10), (11, -5)], fist=7.6, spikesF=((-9, 4), (-4, 9), (3, 9)), spikesB=((8, 5), (3, 9), (-4, 8)),
            t=0., core=.8, eyes=1., mouth=.2, crack=0., seed=3, shards=(), puddle=0., drip=0.)
def glass(f, m, nx, ny, d, hot=None, lo=0., line=None):
    """Bright at its edge, dark in the middle, the light bent into one streak up and one ember down."""
    r = np.sqrt(np.clip(d, 0, 1)); v = .12 + .40 * r ** 3 + .24 * np.clip(nx * LX + ny * LY, 0, 1) * r + lo; f.part(m, GLASS, v, .45, line)
    if hot is not None: f.glow(np.where(m & (r < .86), hot, 0), CORE)
    st = m & (np.abs(np.hypot(nx + .05, ny + .05) - .74) < .075) & (nx < -.18) & (ny < .12) & (ny > -.74); f.ink(st, GLASS, np.full((H, W), .97), 0); st = m & (np.abs(r - .80) < .07) & (nx > .30) & (ny > .28); f.ink(st, GLASS, np.full((H, W), .70), .3)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; at = lambda q: (ox + q[0], min(GROUND + .5, oy + q[1])); t = p['t']; k = p['core']
    if p['puddle'] > 0:
        d = ((X - ox + 2) / (30 * p['puddle'])) ** 2 + ((Y - GROUND + .5) / (3.6 * min(1, p['puddle'] * 1.6))) ** 2; f.ink(d < 1, IRON, .35 + .2 * (1 - d)); f.glow(np.where(d < .8, (1 - d) * p.get('pheat', 1.) * (.7 + .6 * noise(X * .2 + t * 3, Y * .6, 5)), 0), CORE)
    if p.get('gone'):                                          # nothing left but splinters and what was inside
        for x, y, a, z in p['shards']: shard(f, ox + x, min(GROUND + 1, oy + y), math.cos(a) * z, math.sin(a) * z, z * .42, .0, True)
        f.top = 0; f.p = p; return f
    def limb(P, w, lo, spikes=None, fist=0):
        P = [at(q) for q in P]; m, v, q, d = tube(P, w); f.part(m, GLASS, .16 + .42 * d ** 3 + .30 * np.clip(v - .35, 0, 1) + lo, .45); st = m & (v > .80) & (d < .72); f.ink(st, GLASS, np.full((H, W), .95 + lo * 1.4), 0)
        vein = np.clip(1.0 - d * 2.6, 0, 1) * np.clip(1.25 - q * 1.1, 0, 1) * k * (.75 + .4 * np.sin(q * 9 - tau * t)); f.glow(np.where(m & (st == False), vein * (.95 if lo >= 0 else .6), 0), CORE)
        if spikes is not None and fist > 0:
            e = P[-1]
            for a, b in spikes: shard(f, e[0], e[1], a, b, 3.1, lo)
            b_, _, nx, ny = ball(e[0], e[1], fist, fist * .94); glass(f, b_, nx, ny, nx * nx + ny * ny, (.55 - .9 * np.hypot(nx - .1, ny - .15)) * k, lo)
    limb(p['armB'], (5.2, 4.4, 4.4, 4.8), -.09, p['spikesB'], p['fist'] * .92); limb(p['legB'], (6.4, 6., 7.2), -.09); limb(p['legF'], (6.6, 6.2, 7.6), .0)
    bx, by = at(p['body'][:2]); rx, ry = p['body'][2:]
    for a, b, w in ((-13, -21, 4), (-5, -26, 4.4), (12, -22, 4)): shard(f, bx + a * rx / 17.5 * .8, by + b * ry / 19 * .62, a * .62, b * .44, w, -.03)
    # the body: a bubble that was never finished, and the furnace turning in it
    u, w = (X - bx) / rx, (Y - by) / ry; wide = 1 - .10 * np.clip(w, 0, 1) ** 2; d = (u / wide) ** 2 + w ** 2; m = d < 1
    sw = noise(X * .13 + math.sin(tau * t) * .6, Y * .15 - t * 2, 7) * .6 + noise(X * .3 + 9, Y * .3 - t * 4, 8) * .4; c = (1.12 - 1.55 * np.sqrt(((X - bx - 1) / rx) ** 2 + ((Y - by - 3) / ry) ** 2) + (sw - .5) * 1.0) * k; glass(f, m, u / wide, w, d, c)
    if p['crack'] > 0: cracks(f, m, bx, by, rx, ry, p['crack'], p['seed'])
    # neck ring of iron and the head, blown apart
    hx_, hy_ = at(p['head'][:2]); hr, hs = p['head'][2:]; nm, nv, nq, _ = tube([(bx - 1, by - ry * .84), ((bx + hx_) / 2, (by - ry + hy_ + hs) / 2), (hx_ + .5, hy_ + hs * .8)], (6.6, 5.4, 5.6), 24); f.part(nm, IRON, nv + .05); f.ink(nm & (np.abs((nq * 3) % 1 - .5) < .13), IRON, nv * .55)
    for a, b, w2 in ((4, -8, 2.8), (8, -4, 2.6)): shard(f, hx_ + a * .8, hy_ + b * .8, a * 1.15, b * 1.05, w2, -.02)
    m, _, nx, ny = ball(hx_, hy_, hr, hs); glass(f, m, nx, ny, nx * nx + ny * ny, (.24 - .8 * np.hypot(nx - .1, ny + .1)) * k); o = p['eyes']; fx = hx_ - 2.2
    for ex, w3, s in ((-4.1, 2.6, -1), (3.6, 3.1, 1)):
        dx, dy = X - fx - ex, Y - hy_ + .6; e = (dx / w3) ** 2 + (dy / (2.5 * max(.2, o))) ** 2 < 1; e &= dy > -1.3 * o + .5 * dx * -s; f.flat(e & m, (20, 9, 16)); f.glow(np.where(e & m, (.45 + .75 * o) * (1.15 - np.hypot(dx + .3, dy - .5) / 3.), 0), CORE)
    g = p['mouth']; q = (X - fx) / 6.; my = hy_ + 4.2 + .9 * np.abs(q); z = (np.abs(q) < 1) & (np.abs(Y - my - g * 1.8) < .7 + 2.4 * g * np.sqrt(np.clip(1 - q * q, 0, 1))) & m; f.flat(z, (20, 9, 16)); f.glow(np.where(z, .25 + .85 * g * (1 - np.abs(q)), 0), CORE)
    if p['crack'] > .5: cracks(f, m, hx_, hy_, hr, hs, p['crack'] - .3, p['seed'] + 4)
    limb(p['armF'], (5.6, 4.7, 4.8, 5.2), .02, p['spikesF'], p['fist'])
    for x, y, a, s in p['shards']: shard(f, ox + x, min(GROUND + 1, oy + y), math.cos(a) * s, math.sin(a) * s, s * .42, .0, True)
    f.top = hy_ - 14; f.p = p; return f
def shard(f, x, y, a, b, w, lo=0., loose=False):               # a splinter: one face in the light, one in the shade
    L = math.hypot(a, b) or 1; n = (-b / L * w, a / L * w); tip = (x + a * 1.35, y + b * 1.35); root = (x - a * (.9 if loose else .1), y - b * (.9 if loose else .1)); l, r = (x + n[0], y + n[1]), (x - n[0], y - n[1]); mid = (x + a * .12, y + b * .12)
    if n[0] * LX + n[1] * LY < 0: l, r = r, l
    f.part(poly([root, l, tip, r]), GLASS, np.full((H, W), .42 + lo), 0); f.ink(poly([root, l, tip, mid]), GLASS, np.full((H, W), .80 + lo), 0)
def cracks(f, m, x, y, rx, ry, k, seed):
    rng = np.random.default_rng(seed); hot = np.zeros((H, W))
    for i in range(int(3 + 5 * k)):
        a = rng.uniform(0, tau); q = (x + math.cos(a) * rx * .2, y + math.sin(a) * ry * .2); P = [q]
        for j in range(3): a += rng.uniform(-.7, .7); q = (q[0] + math.cos(a) * rx * .32 * k, q[1] + math.sin(a) * ry * .32 * k); P.append(q)
        for q0, q1 in zip(P, P[1:]): s, _, _, _ = tube([q0, q1], (.75, .75), 14); hot = np.maximum(hot, np.where(s, 1., 0))
    f.glow(np.where(m, hot, 0), CORE)
def idle(i):
    t = i / 24; b = math.sin(tau * t); l = math.sin(tau * (t - .15)); l2 = math.sin(tau * (t - .3))
    return figure(t=t, body=(0, -37 - .7 * b, 17.5 + .5 * b, 19 + .6 * b), head=(-5 - .5 * l, -64 - 1.3 * b, 10.5, 9.5), armF=[(-14, -46 - b), (-25 - .4 * b, -42 - .8 * b), (-30 - .7 * l, -31 - .4 * l), (-31 - .9 * l2, -20 + .5 * l2)], armB=[(14, -46 - b), (23 + .4 * b, -42 - .8 * b), (27 + .7 * l, -32), (28 + .9 * l2, -22 + .5 * l2)],
        core=.80 + .08 * math.sin(tau * t * 2), eyes={8: .4, 9: .1, 10: .5}.get(i, 1.), mouth=.2 + .06 * max(0, b))
def attack(i):
    P = [None, dict(t=.05, x=2, body=(1, -36, 18, 18.4), head=(-3, -62, 10.5, 9.5), core=.95, armF=[(-14, -45), (-24, -47), (-28, -55), (-24, -63)], spikesF=((-7, -7), (-1, -10), (6, -8)), mouth=.3), dict(t=.1, x=5, body=(3, -35, 18.6, 17.6), head=(2, -60, 10.6, 9.3), core=1.05, eyes=1.1, armF=[(-13, -44), (-20, -53), (-17, -65), (-7, -73)], spikesF=((-6, -8), (1, -10), (8, -6)), armB=[(16, -44), (26, -43), (32, -37), (35, -29)], mouth=.5),
      dict(t=.16, x=3, y=0, body=(4, -37, 17.6, 19.4), head=(5, -65, 10.4, 9.6), core=1.2, eyes=1.2, armF=[(-10, -48), (-14, -62), (-5, -75), (8, -80)], spikesF=((-3, -9), (5, -9), (10, -4)), fist=8.4, armB=[(17, -45), (27, -40), (33, -32), (34, -22)], legF=[(-7, -20), (-12, -11), (-16, -5)], mouth=.8),
      dict(t=.22, x=-9, body=(-5, -32, 19, 17), head=(-17, -52, 10.8, 9.2), core=1.15, eyes=1.25, armF=[(-20, -38), (-34, -40), (-45, -30), (-51, -13)], spikesF=((-10, 1), (-7, 8), (2, 9)), fist=9, armB=[(10, -42), (20, -49), (27, -46), (32, -39)], spikesB=((9, 0), (7, 7), (4, -8)), legF=[(-9, -18), (-16, -10), (-19, -5)], legB=[(6, -18), (15, -10), (20, -5)], mouth=1., crack=.45, shards=((-68, -28, 2.4, 6), (-73, -12, 2.9, 5), (-60, -42, 1.9, 5))),
      dict(t=.28, x=-10, body=(-5, -31, 19.4, 16.6), head=(-18, -50, 10.9, 9.1), core=1.2, eyes=1.2, armF=[(-20, -37), (-34, -37), (-45, -26), (-51, -10)], spikesF=((-10, 0), (-8, 6), (3, 8)), fist=8.8, armB=[(10, -41), (20, -47), (27, -43), (32, -36)], legF=[(-9, -18), (-16, -10), (-19, -5)], legB=[(6, -18), (15, -10), (20, -5)], mouth=.9, crack=.6, shards=((-76, -40, 1.4, 6), (-84, -18, 2.2, 5), (-66, -56, .9, 5), (-80, -2, 3.0, 4))),
      dict(t=.34, x=-6, body=(-2, -34, 18.4, 18), head=(-11, -57, 10.6, 9.4), core=1., eyes=1., armF=[(-16, -42), (-29, -42), (-38, -33), (-43, -21)], spikesF=((-9, 3), (-5, 9), (3, 9)), fist=8.2, armB=[(12, -44), (22, -46), (27, -38), (29, -29)], mouth=.5, crack=.3, shards=((-84, -30, .5, 5), (-88, -2, 1.2, 4), (-70, -40, 0., 5))),
      dict(t=.6, x=-3, body=(-1, -36, 17.8, 18.8), head=(-8, -62, 10.5, 9.5), core=.9, armF=[(-15, -45), (-27, -43), (-34, -33), (-37, -22)], armB=[(13, -45), (23, -44), (27, -35), (28, -25)], mouth=.3, shards=((-74, -3, .2, 4),)), dict(t=.82, x=-1, body=(0, -37.4, 17.6, 19.2), head=(-5, -65, 10.5, 9.5), armF=[(-14, -46), (-26, -43), (-32, -33), (-33, -22)])]
    if i in (0, 9): return idle(0)
    f = figure(**P[i])
    if i in (4, 5, 6): R = {4: 9, 5: 16, 6: 21}[i]; sparks(f, [(CX - 60 + math.cos(a) * R * 1.3, GROUND - 5 - abs(math.sin(a)) * R, {4: 1.2, 5: 1.2, 6: .7}[i]) for a in (.3, .9, 1.5, 2.1, 2.8)])
    if i == 4: f.glow(np.where((np.hypot((X - CX + 60) / 17, (Y - GROUND + 1) / 4.5) < 1), 1.0 - np.hypot((X - CX + 60) / 17, (Y - GROUND + 1) / 4.5) * .7, 0) * (f.solid == False))
    return f
def hurt(i):
    P = [dict(t=.1, x=5, body=(4, -37, 17.6, 18.6), head=(3, -64, 10.4, 9.5), eyes=.3, mouth=.7, core=1.1, crack=.6, armF=[(-10, -46), (-22, -50), (-32, -49), (-39, -43)], armB=[(18, -46), (27, -52), (30, -60), (28, -68)], spikesB=((-5, -8), (1, -10), (7, -6)), shards=((-22, -56, 2.2, 5), (-30, -30, 2.8, 5))), dict(t=.2, x=10, body=(6, -36, 18, 18), head=(10, -61, 10.6, 9.2), eyes=.15, mouth=.9, core=1.2, crack=.95, armF=[(-8, -45), (-21, -51), (-33, -54), (-43, -52)], armB=[(20, -45), (28, -52), (30, -62), (25, -70)], spikesB=((-6, -8), (0, -10), (6, -7)), legF=[(-7, -20), (-15, -12), (-22, -6)], shards=((-34, -62, 1.6, 6), (-44, -26, 2.4, 5), (-26, -12, 3., 4))),
      dict(t=.3, x=10, body=(4, -36, 18, 18), head=(6, -62, 10.5, 9.4), eyes=.4, mouth=.7, core=1.1, crack=.9, armF=[(-10, -45), (-22, -47), (-32, -44), (-40, -37)], armB=[(18, -45), (27, -48), (31, -55), (30, -63)], shards=((-46, -58, .9, 6), (-56, -18, 1.8, 5), (-34, -2, 2.4, 4))), dict(t=.45, x=6, body=(1, -36.6, 17.8, 18.6), head=(-2, -64, 10.5, 9.5), eyes=.7, mouth=.4, core=1., crack=.6, armF=[(-13, -46), (-24, -43), (-31, -35), (-35, -25)], armB=[(15, -46), (24, -45), (29, -40), (31, -32)], shards=((-52, -40, .3, 6), (-60, -2, 1., 5))), dict(t=.62, x=3, head=(-6, -64, 10.5, 9.5), eyes=.9, core=.9, crack=.35, shards=((-54, -12, 0., 5),)), dict(t=.82, x=1, core=.85)]
    return idle(0) if i == 6 else figure(**P[i])
def cast(i):                                                    # it stokes itself and the glass sets harder
    P = [None, dict(t=.05, body=(0, -35.6, 18, 18.2), head=(-5, -61, 10.6, 9.3), core=.9, armF=[(-14, -44), (-26, -39), (-28, -28), (-22, -20)]), dict(t=.1, body=(0, -33, 19, 16.6), head=(-5, -56, 10.8, 9), core=1., eyes=.5, armF=[(-14, -40), (-26, -35), (-23, -25), (-13, -21)], armB=[(14, -40), (25, -35), (24, -25), (15, -19)], spikesF=((6, -5), (8, 2), (5, 7)), spikesB=((-6, 6), (0, 8), (6, 6)), fist=7.8), dict(t=.17, body=(0, -31.6, 19.8, 15.8), head=(-5, -53, 11, 8.8), core=1.15, eyes=.3, armF=[(-14, -38), (-26, -33), (-22, -23), (-11, -20)], armB=[(14, -38), (25, -33), (23, -23), (13, -18)], spikesF=((6, -5), (8, 2), (5, 7)), spikesB=((-6, 6), (0, 8), (6, 6)), fist=8),
      dict(t=.24, body=(0, -33, 19.4, 16.8), head=(-5, -56, 10.8, 9.1), core=1.35, eyes=.7, armF=[(-14, -40), (-29, -40), (-34, -47), (-31, -57)], armB=[(14, -40), (27, -41), (32, -48), (31, -57)], spikesF=((-8, -6), (-1, -10), (6, -8)), spikesB=((-5, -8), (2, -10), (9, -5)), mouth=.5), dict(t=.30, body=(0, -38, 17.8, 20.4), head=(-5, -67, 10.5, 9.8), core=1.6, eyes=1.25, armF=[(-14, -48), (-28, -54), (-34, -66), (-31, -78)], armB=[(14, -48), (27, -54), (32, -65), (30, -76)], spikesF=((-9, -7), (-1, -12), (7, -9)), spikesB=((-6, -9), (2, -12), (10, -6)), mouth=.9, fist=8.4),
      dict(t=.36, body=(0, -38.6, 18.2, 20.6), head=(-5, -68, 10.6, 9.8), core=1.75, eyes=1.35, armF=[(-14, -49), (-29, -56), (-36, -68), (-34, -80)], armB=[(14, -49), (28, -56), (34, -67), (33, -78)], spikesF=((-10, -8), (-1, -13), (8, -10)), spikesB=((-7, -10), (2, -13), (11, -7)), mouth=1., fist=8.8), dict(t=.42, body=(0, -38, 18, 20.2), head=(-5, -67, 10.5, 9.7), core=1.6, eyes=1.25, armF=[(-14, -48), (-29, -54), (-35, -65), (-34, -76)], armB=[(14, -48), (28, -54), (33, -64), (33, -74)], spikesF=((-10, -7), (-1, -12), (8, -9)), spikesB=((-6, -9), (2, -12), (10, -6)), mouth=.8, fist=8.4),
      dict(t=.52, body=(0, -37.4, 17.8, 19.6), head=(-5, -65.6, 10.5, 9.6), core=1.35, eyes=1.1, armF=[(-14, -47), (-28, -49), (-36, -54), (-38, -62)], armB=[(14, -47), (27, -49), (34, -54), (36, -61)], spikesF=((-10, -3), (-5, -9), (4, -9)), spikesB=((9, -3), (5, -9), (-4, -8)), mouth=.5), dict(t=.65, core=1.1, armF=[(-14, -46), (-27, -45), (-35, -42), (-41, -37)], armB=[(14, -46), (25, -45), (32, -42), (37, -36)], mouth=.35), dict(t=.82, core=.95, armF=[(-14, -46), (-26, -43), (-33, -34), (-36, -25)], armB=[(14, -46), (24, -43), (30, -35), (32, -26)])]
    if i in (0, 11): return idle(0)
    f = figure(**P[i])
    if 5 <= i <= 8: sparks(f, [(CX + x, GROUND - 14 - ((k * 23 + i * 13) % 74), 1.2 if k % 2 else .8) for k, x in enumerate((-44, -24, -12, 12, 24, 42))])
    return f
def death(i):
    if i < 2: return hurt(i)
    A = [(j * tau / 11 + .3, 12 + 7 * ((j * 5) % 4), 5 + (j * 3) % 4) for j in range(11)]                                                      # the splinters: angle, speed, size
    if i < 6:
        k = i - 2; P = [dict(t=.3, x=9, body=(3, -37, 18, 18.6), head=(2, -64, 10.5, 9.5), eyes=1.2, mouth=1., core=1.3, crack=1., armF=[(-12, -46), (-23, -53), (-27, -64), (-22, -73)], armB=[(16, -46), (26, -53), (30, -63), (26, -73)]), dict(t=.36, x=9, body=(2, -36, 18.8, 18.6), head=(-3, -62, 10.8, 9.5), eyes=1.3, mouth=1., core=1.5, crack=1.25, seed=5, armF=[(-13, -45), (-22, -38), (-18, -28), (-8, -26)], armB=[(15, -45), (25, -38), (22, -28), (12, -25)]),
          dict(t=.42, x=9, body=(2, -35.6, 19.8, 19.4), head=(-4, -61, 11.2, 9.8), eyes=1.35, mouth=1., core=1.75, crack=1.5, seed=7, armF=[(-13, -44), (-23, -36), (-18, -26), (-7, -25)], armB=[(15, -44), (26, -36), (22, -26), (11, -24)]), dict(t=.48, x=9, body=(2, -36, 21, 20.6), head=(-4, -62, 11.8, 10.4), eyes=1.4, mouth=1., core=2.1, crack=1.8, seed=9, armF=[(-14, -45), (-25, -37), (-19, -27), (-7, -26)], armB=[(16, -45), (28, -37), (23, -27), (11, -25)])]
        return figure(**P[k])
    k = i - 6; S = []
    for a, v, s in A: q = k + 1.2; x = 9 + math.cos(a) * v * (q * .62) ** .8; y = -36 + math.sin(a) * v * .8 * (q * .62) ** .8 + 2.4 * q * q * .55; S.append((x, min(-1, y), a + q * .7 if y < -1 else round((a + 2) / math.pi) * math.pi + .1, s))
    f = figure(x=0, gone=1, t=k * .1, shards=S, puddle=[.35, .62, .82, .94, 1., 1.02, 1.02, 1.02, 1.02, 1.02, 1.02][k], pheat=[1.3, 1.25, 1.1, .95, .8, .65, .5, .38, .28, .2, .1][k])
    if k < 4: f.glow(blast(CX + 9, GROUND - 37, [27, 36, 38, 30][k], [1.6, 1.05, .62, .36][k], k + 4))
    f.gone = {12: .10, 13: .30, 14: .55, 15: .82, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
