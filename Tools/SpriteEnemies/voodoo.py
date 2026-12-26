"""Muñeco Vudú: sackcloth, a button, pins and somebody else's heart. What you do to yourself, it keeps."""
from kit import *
SACK = ramp('24161f', '4b2f30', '78533c', 'a57c4e', 'cda66b', 'ecd299', 'fdf0c8'); THREAD = ramp('3a0d18', '8a1c2c', 'cf3b3f', 'f7805f'); STEEL = ramp('2b2c3e', '6b7088', 'b4bccb', 'f4f7fb'); BUTTON = ramp('12182f', '27406b', '4c7aa6', 'a3d3df'); YARN = ramp('150f1c', '2f2234', '55405a')
STUFF = ramp('5a4a50', 'a8968a', 'e0d3bc', 'fffaf0')
PALETTE = SACK + THREAD + STEEL + BUTTON + YARN + STUFF
BASE = dict(x=0, y=0, hx=-1., hy=-47., hr=15.5, hs=1., ht=0., bx=0., by=-20., bw=11.5, bh=13.5, armF=[(-9, -27), (-16, -23), (-21, -17), (-24, -13)], armB=[(9, -27), (15, -23), (18, -16), (19, -10)], legF=[(-5, -10), (-7, -5), (-8, 0)], legB=[(5, -10), (7, -5), (8, 0)],
            needle=None, eyes=1., mouth=.25, heart=0., hair=0., pins=((-6, -9, 2.3), (7, -3, -.35), (3, 8, .9)), puff=(), rip=0.)
def weave(m, v, dx, dy): return v - .13 * ((np.floor(dx + 64) % 3 == 0) & (np.floor(dy + 64) % 2 == 0)) - .07 * (np.floor(dy + 64) % 3 == 0) + .16 * (noise(dx * .17 + 9, dy * .17 + 7, 4) - .5)
def seam(f, pts, r=THREAD, k=4):                                # a seam and its stitches across
    m, v, q, _ = tube(pts, (.75, .75), 40); m &= f.solid; f.rgb[m] = r[1]; t = np.linspace(0, 1, 60); c = curve(pts, t)
    for j in range(k):
        i = int((j + .5) / k * 59); dx, dy = c[min(59, i + 2)] - c[max(0, i - 2)]; L = math.hypot(dx, dy) or 1; n = (-dy / L, dx / L); s, _, _, _ = tube([(c[i][0] - n[0] * 2.1, c[i][1] - n[1] * 2.1), (c[i][0] + n[0] * 2.1, c[i][1] + n[1] * 2.1)], (.7, .7), 8); s &= f.solid; f.rgb[s] = r[2]
def pin(f, x, y, a, L=8., c=THREAD):
    q = (x + math.cos(a) * L, y - math.sin(a) * L); m, v, _, _ = tube([(x, y), q], (.7, .7), 14); f.part(m, STEEL, v + .25); b, bv, _, _ = ball(q[0], q[1], 2.1); f.part(b, c, bv + .2)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; at = lambda a: (ox + a[0], min(GROUND + 1.5, oy + a[1]))
    def limb(P, w, lo, hand=True):
        P = [at(q) for q in P]; m, v, q, _ = tube(P, w); f.part(m, SACK, weave(m, v + lo, X - P[0][0], Y - P[0][1]));
        k = m & (np.abs(q - .80) < .05); f.rgb[k] = THREAD[1 if lo < 0 else 2]
        if hand:                                               # the threads of the stump come loose
            e, b = P[-1], P[-2]; dx, dy = e[0] - b[0], e[1] - b[1]; L = math.hypot(dx, dy) or 1
            for s in (-.7, 0, .7): h, hv, _, _ = tube([e, (e[0] + dx / L * 4 - dy / L * s * 4, e[1] + dy / L * 4 + dx / L * s * 4)], (1.1, .6), 8); f.part(h, SACK, hv + lo)
    limb(p['armB'], (4.2, 4.4, 4.2, 3.8), -.20); limb(p['legB'], (4.8, 4.8, 5.2), -.16, False); limb(p['legF'], (4.9, 5., 5.5), 0, False)
    bx, by = at((p['bx'], p['by'])); m, v, _, _ = ball(bx, by, p['bw'], p['bh']); f.part(m, SACK, weave(m, v * .94, X - bx, Y - by)); seam(f, [(bx + 2, by - p['bh'] + 2), (bx + .5, by), (bx + 1.5, by + p['bh'] - 3)], k=5)
    hxx, hyy = bx - 4.5, by - 2.5; g = p['heart']; d = ((X - hxx) / 5.) ** 2 + ((Y - hyy) / 4.6 - .38 * np.sqrt(np.abs(X - hxx) / 5.)) ** 2; hm = (d < 1) & m; f.part(hm, THREAD, .62 - (X - hxx) * .05 - (Y - hyy) * .05)
    if g > .5: f.glow(np.where(d < 1 + .0, g * (1.05 - .6 * d), 0) * hm, HEXED)
    # head: the seams of a sack, a button, a cross and a mouth sewn shut
    cx, cy = at((p['hx'], p['hy'])); r = p['hr']; m, v, nx, ny = ball(cx, cy, r * (2 - p['hs']), r * p['hs'] * .94, p['ht']); f.part(m, SACK, weave(m, v, X - cx, Y - cy)); c, s = math.cos(p['ht']), math.sin(p['ht']); hd = lambda a, b: (cx + a * c - b * s, cy + a * s + b * c)
    for i, (a, b, u, w) in enumerate(((-3, -13, -6, -9), (1, -14, 1, -12), (5, -13, 8, -8), (-1, -14, -2, -13), (3, -13.5, 5, -12))):
        q0, q1 = hd(a, b), hd(a + u * .5 + p['hair'], b + w * .5); q2 = hd(a + u * .9 + p['hair'] * 2.2, b + w * .72); h, hv, _, _ = tube([q0, q1, q2], (1.3, 1.1, .7), 14); f.part(h, YARN, hv + .1)
    seam(f, [hd(3, -13), hd(4.4, -6), hd(3, 1)], k=3); o = p['eyes']
    ex, ey = hd(5.2, -.5); b, bv, _, _ = ball(ex, ey, 4.4, 4.4 * max(.35, min(1, o))); f.part(b, BUTTON, bv + .1); ring = b & (np.hypot(X - ex, Y - ey) > 2.7); f.ink(ring, BUTTON, bv + .32)
    for a, e in ((-1.1, -1), (1.1, 1)): f.flat((np.abs(X - ex - a) < .6) & (np.abs(Y - ey - e) < .6), BUTTON[0])
    sx, sy = hd(-7., -1.2); hole = ((X - sx) / 3.7) ** 2 + ((Y - sy) / (4.2 * max(.3, min(1.2, o)))) ** 2 < 1; f.flat(hole & m, (20, 9, 16)); f.glow(np.where(hole & m, (.25 + .8 * o) * (1.1 - np.hypot(X - sx + .8, Y - sy - .6) / 3.2), 0), HEXED)
    my = 7.2; g = p['mouth']; q = [hd(-9.5, my - 2 - 1.5 * g), hd(-4, my + .5), hd(2, my + .3), hd(8, my - 2.5 - 1.5 * g)]; mm, _, mq, md = tube(q, (.6 + 1.6 * g, 1.2 + 3.4 * g, 1.2 + 3.2 * g, .6 + g), 40); mm &= m; f.flat(mm, (20, 9, 16))
    if g > .5: f.glow(np.where(mm, (1 - md) * g * .8, 0), HEXED)
    for k in range(6):
        i = (k + .6) / 6.2; z = curve(q, i); st, _, _, _ = tube([(z[0] - .5, z[1] - 2 - 2.6 * g), (z[0] + .5, z[1] + 2 + 2.6 * g)], (.7, .7), 10); f.rgb[st & m] = THREAD[2]; f.lit &= ~(st & m)
    for a, b, an in p['pins'][:2]: z = (bx + a * p['bw'] / 11.5, by + b * p['bh'] / 13.5); pin(f, z[0], z[1], an, 8, THREAD if a > 0 else BUTTON)
    hp = hd(9.5, -8.5); pin(f, hp[0], hp[1], .75 - p['ht'], 8, GOLDP)
    if p['needle']:                                            # the big one: it is for you
        (a, b), (u, w) = p['needle']; P0, P1 = at((a, b)), at((u, w)); nm, nv, nq, _ = tube([P0, P1], (1.5, 1.2, .5), 50); f.part(nm, STEEL, nv + .25); L = math.hypot(P1[0] - P0[0], P1[1] - P0[1]) or 1; e = (P0[0] - (P1[0] - P0[0]) / L * 1.5, P0[1] - (P1[1] - P0[1]) / L * 1.5); r2 = np.hypot(X - e[0], Y - e[1]); f.part((r2 < 3.1) & (r2 > 1.1), STEEL, .7 - (Y - e[1]) * .1)
        th, tv, _, _ = tube([e, (e[0] + 4, e[1] + 5), (e[0] + 2, e[1] + 10), (e[0] + 6 + p['hair'], e[1] + 14)], (.7, .7), 24); f.part(th, THREAD, tv + .3)
    limb(p['armF'], (4.4, 4.6, 4.4, 4.), .02)
    for x, y, q in p['puff']: b, bv, _, _ = ball(ox + x, min(GROUND + 1, oy + y), q, q * .85); f.part(b, STUFF, bv + .1)
    f.top = cy - r - 8; f.p = p; return f
GOLDP = ramp('5a3410', 'b8791f', 'f2c04c', 'fff0ae'); PALETTE = PALETTE + GOLDP
TEST = [dict(needle=((-25, -13), (-29, -46))), dict(x=4, hy=-40, hs=.86, by=-17, bh=11.5, bw=13, eyes=.4, mouth=.05, heart=.9, armF=[(-9, -23), (-16, -18), (-13, -12), (-6, -13)]), dict(x=-10, hx=-9, ht=-.25, mouth=.9, eyes=1.2, armF=[(-11, -29), (-19, -33), (-28, -34), (-34, -33)], armB=[(9, -28), (17, -33), (23, -39), (26, -46)], legB=[(5, -10), (12, -6), (19, 0)], legF=[(-6, -10), (-12, -7), (-14, 0)], needle=((-30, -33), (-62, -31)), hair=2)]
del TEST
HAND, TIP = (-25, -13), (-29, -46)
def idle(i):
    t = i / 24; b = math.sin(tau * t); l = math.sin(tau * (t - .16)); l2 = math.sin(tau * (t - .3)); up = [0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0][i]
    return figure(hy=-47 - up - .5 * b, hx=-1 + .8 * l, ht=.05 * l, by=-20 - .5 * b, bh=13.5 + .4 * b, hair=1.6 * l2, armF=[(-9, -27 - up * .5), (-16 - .3 * b, -23 - up * .5), (-21 - .6 * l, -17 - .6 * l), (-24 - .8 * l, -13 - 1.0 * l)], armB=[(9, -27), (15 + .4 * l, -23), (18 + .9 * l, -16), (19 + 1.4 * l2, -10 - .4 * l2)],
        needle=((HAND[0] - .8 * l, HAND[1] - l), (TIP[0] - 3.2 * l2, TIP[1] - .5 * l)), eyes=1. if i not in (15, 16) else .3, heart=[0, .62, .78, .62][i % 12] if i % 12 < 4 else 0, mouth=.25 + .04 * l)
def attack(i):
    P = [None, dict(x=3, hx=1, hy=-45, by=-19, bh=12.6, eyes=.8, armF=[(-9, -26), (-15, -20), (-15, -13), (-11, -9)], needle=((-11, -9), (-42, -18)), hair=-1, ht=.06),
      dict(x=7, hx=4, hy=-42, hs=.93, by=-18, bh=11.6, bw=12.6, eyes=.6, mouth=.1, armF=[(-8, -25), (-10, -17), (-1, -14), (7, -15)], armB=[(9, -26), (15, -29), (21, -28), (25, -23)], needle=((6, -15), (-27, -21)), hair=-3, ht=.14),
      dict(x=-2, y=8, hx=-6, hy=-47, ht=-.12, by=-20, mouth=.7, eyes=1.15, armF=[(-10, -28), (-15, -34), (-13, -40), (-7, -42)], armB=[(9, -27), (17, -28), (24, -32), (29, -38)], legF=[(-6, -10), (-13, -8), (-18, -9)], legB=[(5, -10), (12, -8), (18, -12)], needle=((-8, -42), (-43, -43)), hair=5),
      dict(x=-15, hx=-10, hy=-44, ht=-.28, by=-19, bx=-2, mouth=1., eyes=1.25, armF=[(-12, -27), (-20, -31), (-29, -31), (-36, -29)], armB=[(8, -27), (17, -31), (24, -37), (28, -44)], legF=[(-7, -10), (-13, -7), (-16, 0)], legB=[(4, -10), (13, -7), (22, 0)], needle=((-33, -29), (-70, -25)), hair=7),
      dict(x=-16, hx=-10, hy=-43, ht=-.24, by=-18.5, bx=-2, mouth=.95, eyes=1.2, armF=[(-12, -26), (-20, -29), (-29, -28), (-36, -26)], armB=[(8, -26), (17, -29), (24, -34), (29, -39)], legF=[(-7, -10), (-13, -7), (-16, 0)], legB=[(4, -10), (13, -7), (22, 0)], needle=((-33, -26), (-70, -21)), hair=3),
      dict(x=-10, hx=-5, hy=-45, ht=-.10, by=-19, mouth=.6, armF=[(-10, -27), (-18, -27), (-25, -23), (-30, -19)], armB=[(9, -27), (17, -27), (22, -28), (26, -28)], legF=[(-6, -10), (-10, -6), (-12, 0)], legB=[(5, -10), (10, -6), (15, 0)], needle=((-29, -19), (-59, -34)), hair=-3),
      dict(x=-4, hx=-2, hy=-47, ht=.04, mouth=.4, armF=[(-9, -27), (-17, -25), (-23, -20), (-27, -16)], armB=[(9, -27), (16, -24), (20, -20), (22, -16)], needle=((-27, -16), (-44, -45)), hair=-2.4), dict(x=-1, hx=0, hy=-48, ht=.05, mouth=.3, armF=[(-9, -27), (-16, -24), (-22, -18), (-25, -14)], needle=((-26, -14), (-35, -46)), hair=1)]
    return idle(0) if i in (0, 9) else figure(**P[i])
def hurt(i):
    P = [dict(x=5, hx=4, hy=-46, ht=.22, hs=.92, by=-20, eyes=.3, mouth=.7, armF=[(-9, -28), (-18, -32), (-25, -31), (-31, -27)], armB=[(9, -28), (14, -35), (14, -43), (11, -49)], needle=((-31, -27), (-52, -52)), hair=-5, puff=((-14, -34, 3), (-18, -24, 2.4))),
      dict(x=10, hx=8, hy=-43, ht=.36, hs=.86, by=-19, bh=12, bw=12.6, eyes=.2, mouth=.85, armF=[(-8, -27), (-19, -30), (-28, -34), (-35, -36)], armB=[(10, -27), (17, -34), (19, -43), (17, -50)], legF=[(-5, -10), (-12, -8), (-17, -4)], needle=((-35, -36), (-47, -66)), hair=-6, puff=((-22, -38, 3.2), (-27, -22, 2.6), (-18, -48, 2))),
      dict(x=10, hx=6, hy=-44, ht=.20, hs=.95, by=-19, eyes=.25, mouth=.6, armF=[(-8, -27), (-18, -26), (-27, -26), (-33, -23)], armB=[(10, -27), (18, -30), (23, -34), (26, -38)], needle=((-33, -23), (-55, -47)), hair=3, puff=((-29, -30, 2.8), (-34, -14, 2.4), (-25, -48, 1.6))),
      dict(x=6, hx=0, hy=-46, ht=-.08, by=-20, eyes=.6, mouth=.4, armF=[(-9, -27), (-17, -21), (-23, -15), (-26, -9)], needle=((-27, -9), (-44, -37)), hair=4, puff=((-34, -8, 2.4), (-39, -2, 2))), dict(x=3, hx=-2, hy=-48, ht=-.06, eyes=.9, armF=[(-9, -27), (-16, -22), (-22, -15), (-25, -10)], needle=((-26, -10), (-35, -42)), hair=-1.4, puff=((-39, 0, 2),)), dict(x=1, hx=-1, hy=-47.5, needle=((-25, -12), (-31, -45)))]
    return idle(0) if i == 6 else figure(**P[i])
def cast(i):                                                    # it drives the needle into its own heart, and it is yours that answers
    P = [None, dict(hx=0, hy=-46, ht=.05, armF=[(-9, -27), (-16, -25), (-20, -27), (-21, -32)], needle=((-21, -32), (-24, -65)), eyes=.9), dict(hx=1, hy=-46, ht=.10, eyes=.8, armF=[(-9, -28), (-17, -31), (-20, -39), (-19, -46)], armB=[(9, -28), (12, -24), (8, -20), (3, -19)], needle=((-19, -46), (-42, -69)), heart=.55),
      dict(hx=3, hy=-47, ht=.18, eyes=1., mouth=.4, armF=[(-10, -29), (-20, -34), (-27, -42), (-28, -50)], armB=[(9, -28), (12, -23), (7, -19), (1, -18)], needle=((-29, -50), (-61, -62)), heart=.6, hair=2), dict(hx=4, hy=-48, ht=.22, eyes=1.1, mouth=.55, armF=[(-10, -29), (-21, -35), (-30, -42), (-34, -49)], armB=[(9, -28), (12, -23), (7, -19), (1, -18)], needle=((-37, -51), (-68, -63)), heart=.7, hair=3),
      dict(hx=-3, hy=-42, hs=.90, ht=-.12, by=-18, bh=11.6, bw=13, eyes=.3, mouth=.9, armF=[(-10, -25), (-20, -26), (-25, -22), (-23, -18)], armB=[(9, -25), (14, -21), (9, -17), (3, -17)], needle=((-26, -17), (-4, -20)), heart=1.1, hair=-5),
      dict(hx=-2, hy=-43, hs=.92, ht=-.08, by=-18, bh=12, bw=12.8, eyes=1.35, mouth=1., armF=[(-10, -25), (-20, -26), (-25, -22), (-23, -18)], armB=[(9, -25), (14, -21), (9, -17), (3, -17)], needle=((-26, -17), (-4, -20)), heart=1.3, hair=-2), dict(hx=-1, hy=-45, ht=-.04, by=-19, eyes=1.3, mouth=.95, armF=[(-10, -26), (-20, -27), (-25, -23), (-24, -19)], armB=[(9, -26), (18, -30), (24, -36), (27, -43)], needle=((-26, -18), (-4, -21)), heart=1.3, hair=2),
      dict(hx=0, hy=-47, ht=.03, eyes=1.2, mouth=.7, armF=[(-10, -27), (-20, -26), (-27, -23), (-29, -21)], armB=[(9, -27), (18, -30), (24, -34), (28, -40)], needle=((-31, -21), (-10, -22)), heart=1.1, hair=1), dict(hx=-1, hy=-47, eyes=1.1, mouth=.4, armF=[(-9, -27), (-17, -24), (-24, -21), (-29, -20)], armB=[(9, -27), (16, -25), (21, -23), (24, -21)], needle=((-30, -20), (-57, -34)), heart=.85), dict(hx=-1, hy=-47.5, armF=[(-9, -27), (-16, -23), (-22, -17), (-26, -14)], needle=((-26, -14), (-40, -44)), heart=.55)]
    if i in (0, 11): return idle(0)
    f = figure(**P[i]); x, y = CX - 4.5, GROUND - 21
    if i in (5, 6, 7, 8, 9): R = {5: 8, 6: 17, 7: 26, 8: 33, 9: 38}[i]; k = {5: 1.2, 6: 1.2, 7: 1.2, 8: .8, 9: .6}[i]; sparks(f, [(x + math.cos(a * tau / 9 + i * .2) * R, y + math.sin(a * tau / 9 + i * .2) * R * .8, k) for a in range(9)], HEXED)
    if i in (6, 7): d = np.hypot(X - x, (Y - y) * 1.15); f.glow(np.where((np.abs(d - {6: 12, 7: 21}[i]) < 1.3) & (noise(np.arctan2(Y - y, X - x) * 3, d * .1, 9) > .38), .7, 0), HEXED)
    return f
def death(i):
    if i < 2: return hurt(i)
    lie = dict(armF=[(-9, -9), (-17, -6), (-24, -2), (-31, 0)], armB=[(10, -7), (18, -5), (25, -2), (31, 0)], legF=[(-4, -6), (6, -3), (16, 0)], legB=[(6, -6), (15, -4), (24, 0)])
    P = [dict(x=9, hx=6, hy=-48, ht=.16, eyes=1.3, mouth=1., heart=1.2, armF=[(-9, -29), (-17, -37), (-21, -46), (-21, -54)], armB=[(10, -29), (18, -36), (21, -45), (20, -53)], hair=4, puff=((-9, -22, 3), (6, -26, 3))), dict(x=9, hx=5, hy=-45, ht=.30, eyes=.9, mouth=.8, heart=.9, by=-19, armF=[(-9, -27), (-18, -31), (-26, -33), (-32, -30)], armB=[(10, -27), (19, -31), (26, -34), (31, -32)], hair=-3, puff=((-12, -24, 3.6), (8, -30, 3.4), (-4, -13, 3), (17, -20, 2.4))),
      dict(x=8, hx=2, hy=-39, ht=.10, eyes=.6, mouth=.6, heart=.55, by=-16, bh=12, armF=[(-9, -23), (-16, -20), (-20, -13), (-21, -6)], armB=[(10, -23), (17, -20), (21, -13), (22, -6)], legF=[(-5, -7), (-12, -5), (-15, 0)], legB=[(5, -7), (12, -5), (16, 0)], puff=((-19, -28, 3.4), (18, -36, 3), (-13, -9, 3.6), (24, -16, 2.6))), dict(x=7, hx=-4, hy=-31, ht=-.18, eyes=.4, mouth=.5, heart=.25, by=-13, bh=10.5, bw=12.5, armF=[(-9, -18), (-17, -14), (-22, -7), (-25, 0)], armB=[(10, -18), (17, -14), (22, -7), (25, 0)], legF=[(-5, -6), (-13, -4), (-19, 0)], legB=[(5, -6), (13, -4), (19, 0)], puff=((-29, -22, 3), (26, -26, 2.8), (-24, -3, 3.4), (30, -7, 2.8)), hair=-4),
      dict(x=7, hx=-13, hy=-19, ht=-.55, hs=.95, eyes=.25, mouth=.4, by=-10, bh=8.6, bw=13, hair=-3, puff=((-36, -12, 2.8), (33, -14, 2.4), (-33, 0, 3.2), (36, 0, 3)), **lie), dict(x=7, hx=-17, hy=-12.5, ht=-.85, hs=.88, eyes=.18, mouth=.3, by=-8, bh=7, bw=13.6, puff=((-41, -4, 2.6), (39, -5, 2.4), (-36, 0, 3), (38, 0, 2.8)), **lie), dict(x=7, hx=-17, hy=-14, ht=-.80, hs=.94, eyes=.12, mouth=.25, by=-7.5, bh=6.6, bw=13.8, puff=((-42, 0, 2.8), (41, 0, 2.6), (-36, 0, 3)), **lie),
      dict(x=7, hx=-17, hy=-11.5, ht=-.88, hs=.82, eyes=.06, mouth=.22, by=-6.6, bh=6, bw=14, puff=((-42, 0, 2.8), (41, 0, 2.6), (-36, 0, 3)), **lie), dict(x=7, hx=-17, hy=-11, ht=-.88, hs=.78, eyes=0, mouth=.2, by=-6.2, bh=5.6, bw=14.2, puff=((-42, 0, 2.8), (41, 0, 2.6), (-36, 0, 3)), **lie)]
    f = figure(**P[min(i - 2, 8)]); f.gone = {11: .08, 12: .24, 13: .44, 14: .66, 15: .88, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
