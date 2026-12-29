"""Molinillo de Huesos: the grinder that used to be screwed to the kitchen table. It took the screw with it, and hops on it. All of its front is mouth."""
import kit; CANVAS = (318, 190, 172, 170); kit.canvas(*CANVAS)
from kit import *
ENAM = ramp('22061a', '5a0c24', '9c1a2c', 'd83a34', 'f87a58', 'ffcaa4'); IRON = ramp('100e1a', '34303e', '5e5a68', '9490a0', 'cac8d2'); STEEL = ramp('28324a', '64789a', 'a8bcd2', 'e6f2f8', 'ffffff'); BONE = ramp('54404a', '9a8478', 'd8c8a4', 'f6eed2', 'fffff4'); GILT = ramp('6a3a14', 'c48a2a', 'f6d264', 'fff6c0'); WOOD = ramp('2c140e', '683a1c', 'a86c30', 'dca45a'); PIT = ramp('07040a', '1e0712', '3e0c1c'); COLD = ramp('0e4a78', '2ea4dc', 'a6ecff', 'ffffff'); FLOUR = ramp('8a7c84', 'bcb0a8', 'e4dcc8', 'fffaec')
PALETTE = ENAM + IRON + STEEL + BONE + GILT + WOOD + PIT + FLOUR
#  hip: the plate of its clamp; tl: how the body tips on it; foot: the pad of its only leg; maw: how big the mouth gets; sp: the turn of the blades; blur: how fast they go; cr: the turn of the crank; bn: how high each bone jumps; stuck: the bone that does not go in; mouthx: how far the mouth is thrust
BASE = dict(hip=(2., -27.), tl=0., sq=1., foot=(0., 0., 0.), maw=1., sp=.4, blur=0., cr=.9, bn=(0., 0., 0., 0., 0.), eyes=.92, brow=.6, look=(-1.5, .5), stuck=0., thrust=0., spill=0., late=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['hip'][0], GROUND + p['hip'][1]; c, s = math.cos(p['tl']), math.sin(p['tl']); sq = p['sq']; cv = p['late']
    def T(q): h = -q[1] / 60; u = q[0] / sq ** .5 + cv * h * abs(h); v = q[1] * sq; return (ox + u * c - v * s, oy + u * s + v * c) + tuple(q[2:])
    P = lambda *L: [T(q) for q in L]; lx, ly = (X - ox) * c + (Y - oy) * s, -(X - ox) * s + (Y - oy) * c
    chip = noise(lx * .19 + 7, ly * .19 + 3, 12) + .3 * noise(lx * .6, ly * .6, 13)
    def enamel(m, R, lo=0., much=1.0): v = relief(m, R); f.part(m, ENAM, v + lo + .08 * (noise(lx * .3, ly * .3, 5) - .5)); z = m & (chip > much); f.flat(grow(z) & m, ENAM[1]); f.ink(z, IRON, v + .06); return m
    # the leg: a screw with a pad below and a wing nut for a knee
    fx, fy = CX + p['foot'][0], min(GROUND, GROUND + p['foot'][1]); fc, fs = math.cos(p['foot'][2]), math.sin(p['foot'][2]); F = lambda *L: [(fx + u * fc - v * fs, fy + u * fs + v * fc) + tuple(e) for u, v, *e in L]
    a, b = F((0, -5))[0], T((0, 0)); d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; m, v, q, _ = tube([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (4.4, 4.2, 4.4), 40); f.part(m, STEEL, v * .75 + .26 * np.sin((q * d + (X - a[0]) * .35) * 1.5) - .02); f.form(F((-14, .4, 1), (-13, -4), (-6, -7), (6, -7), (13, -4), (14, .4, 1)), IRON, 4, .08); f.stroke(F((-10, -3.8), (-4, -5.8)), IRON[4], .7)
    k = p['cr'] * .5; w = math.cos(k); z = ((a[0] * .62 + b[0] * .38), (a[1] * .62 + b[1] * .38)); f.orb(z[0], z[1], 5.4, 3.8, GILT, -.04)
    for e in (-1, 1): f.orb(z[0] + e * (4 + 6 * abs(w)), z[1] - 1.4 * e * w, 2 + 3 * abs(w), 3.4, GILT, .02 - .14 * (e > 0))
    # the crank: it wags like a tail
    ca, sa = math.cos(p['cr']), math.sin(p['cr']); q0 = T((22, -23)); q1 = T((29 + 3 * ca, -23)); q2 = T((31 + 4 * ca, -23 - 21 * sa)); q3 = T((45 + 3 * ca, -23 - 22.5 * sa)); back = ca < 0
    def crank():
        f.limb([q0, q1], (3.6, 3.2), IRON, .04, n=12); f.limb([q1, ((q1[0] + q2[0]) / 2 + 1.4 * ca, (q1[1] + q2[1]) / 2), q2], (3.2, 2.5, 2.8), IRON, .10, n=26); f.orb(*q2[:2], 3.4, 3.2, IRON, .12); f.limb([((q2[0] * .7 + q3[0] * .3), (q2[1] * .7 + q3[1] * .3)), ((q2[0] + q3[0]) / 2, (q2[1] + q3[1]) / 2), q3], (3., 4.4, 3.4), WOOD, .12, n=16)
    if back: crank()
    # the stem and the plates of the clamp
    enamel(ring(P((-9, -14), (-6.4, -6), (-7, -1), (8, -1), (7, -6), (11, -14))), 5, -.10); f.form(P((-15, -4, 1), (13, -4, 1), (14, 1.4, 1), (-15.6, 1.4, 1)), IRON, 3, .10); f.stroke(P((-14, -3), (12, -3)), IRON[4], .5)
    # what there is to grind: it looks out of the hopper
    bn = p['bn']; top = -61
    f.form(P((-26, top + 1), (-14, top - 4.6), (0, top - 6), (15, top - 4.6), (27, top + 1), (14, top + 5), (0, top + 6), (-14, top + 5)), ENAM, 4, -.22)
    def femur(x, y, g, L, w, lo=0.):
        q = T((x, y)); g += p['tl']; gx, gy = math.sin(g), -math.cos(g); A, Z = (q[0], q[1]), (q[0] + gx * L, q[1] + gy * L); f.limb([A, ((A[0] + Z[0]) / 2, (A[1] + Z[1]) / 2), Z], (w, w * .78, w), BONE, lo, n=24)
        m = np.zeros((H, W), bool)
        for e in (-1, 1): m |= np.hypot(X - Z[0] + gy * e * w * 1.0 - gx * .8, Y - Z[1] - gx * e * w * 1.0 - gy * .8) < w * 1.22
        f.part(m, BONE, relief(m, 3) + lo + .06)
    if p['spill'] < .5: femur(15, top + 6 - bn[0], .62, 19, 2.8, -.06); femur(-13, top + 6 - bn[1], -.50, 17, 2.5, -.02)
    if p['spill'] < .5:
        for x, g, L in ((7, .05, 18),): q = [T((x, top + 5 - bn[2])), T((x + g * L * .6 + 1, top + 5 - bn[2] - L * .7)), T((x + g * L * .6 + 6, top + 3 - bn[2] - L)), T((x + g * L * .6 + 11, top + 6 - bn[2] - L))]; f.limb(q, (1.9, 1.9, 1.8, .8), BONE, -.02, n=30)
        # a small skull, that has not lost its good humour
        q = T((-2.4, top - 4 - bn[3])); g = p['tl'] + .1 - bn[3] * .03; gc, gs = math.cos(g), math.sin(g); S = lambda *L: [(q[0] + u * gc - v * gs, q[1] + u * gs + v * gc) + tuple(e) for u, v, *e in L]; f.form(S((-7, 0), (-6.4, -6), (0, -9), (6.4, -6), (7, 0), (4.4, 3.4), (4, 7.6), (-4, 7.6), (-4.6, 3.4)), BONE, 5, .10)
        for u in (-3.3, 2.5): e = S((u, -.4))[0]; f.flat(np.hypot((X - e[0]) / 2.2, (Y - e[1]) / 2.5) < 1, PIT[0])
        e = S((-.4, 3))[0]; f.flat(np.hypot(X - e[0], Y - e[1]) < .9, PIT[0]); [f.stroke(S((u, 4.8), (u, 7.6)), BONE[0], .5) for u in (-2.2, 0, 2.2)]
    # barrel, neck and hopper: all of one casting
    enamel(ring(P((-20, -39, 1), (-6, -36), (10, -34.4), (20, -32), (24, -23), (20, -14), (10, -10), (-6, -8), (-20, -5, 1))), 10, -.06, .98); f.stroke(P((17, -32.4), (19.6, -23), (17, -13.4)), GILT[1], .8); f.stroke(P((14, -33), (16.6, -23), (14, -12.8)), GILT[1], .5)
    hop = enamel(ring(P((-27, top + .6, 1), (-25, -52), (-17, -42), (-11, -36), (-10, -31), (12, -31), (13, -36), (18, -42), (25, -52), (28, top + .6, 1), (14, top + 5), (0, top + 6.4), (-14, top + 5))), 11, .05, 1.02)
    f.stroke(P((-24.4, -54), (-17, -45), (-9.6, -37.6)), ENAM[5], .7, hop)
    for g in (0, 1): f.stroke(P((-23.6 + g * 2.6, -50.6 + g * 4), (-10, -45.6 + g * 3.6), (0, -44.8 + g * 3.4), (11, -45.6 + g * 3.6), (24.6 - g * 2.6, -50.6 + g * 4)), GILT[2 - g], .6, hop) if g == 1 else None
    m = tube(P((-27.4, top), (-14, top + 5), (0, top + 6.6), (15, top + 5), (28.4, top)), (2.2, 2.4, 2.4, 2.4, 2.2), 60)[0]; f.part(m, IRON, relief(m, 3) + .12); [f.flat(np.hypot(X - w_[0], Y - w_[1]) < .8, IRON[0]) for w_ in P((-20, top + 3.4), (-8, top + 6.2), (7, top + 6.2), (20, top + 3.4))]
    if not back: crank()
    # eyes on the hopper: the bones weigh on its brow
    b = p['brow']
    for x, w, n in ((-9.4, 6.4, 1), (8.4, 6., -1)):
        q = T((x, -49)); f.flat(np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 6.6) < 1, PIT[0]); f.eye(q[0], q[1], w, 5.6, COLD, p['eyes'], n * (.26 + .36 * b) + p['tl'] * .8, PIT[0], look=p['look']); f.flat((np.hypot((X - q[0] - p['look'][0]) / 1.5, (Y - q[1] - p['look'][1]) / 2.) < 1) & (p['eyes'] > .3), PIT[0])
        f.form(P((x - 8.4 * n, -55 - .8 * b), (x + 1 * n, -56), (x + 7.6 * n, -52 + 2.6 * b), (x + 6.8 * n, -49.4 + 2.6 * b), (x + 1 * n, -53 + .6 * b), (x - 8 * n, -52.4 - .8 * b)), IRON, 2, .10 - .08 * (n < 0))
    # the mouth: a ring that screws on, and inside it four blades that are never still
    th = p['thrust']; mw = p['maw']; q = T((-21 - th, -22 + th * .10)); rx, ry = 14.6 * mw, 19.4 * mw; tl = p['tl'] - .06
    if th > 2: g = T((-14, -22)); f.limb([g, ((g[0] + q[0]) / 2, (g[1] + q[1]) / 2), q], (14.4, 15, 15.6 * mw), IRON, -.06, lambda e, r_: .14 * np.sin(e * th * .9), n=30)
    cu, su = math.cos(tl), math.sin(tl); eu, ev = ((X - q[0]) * cu + (Y - q[1]) * su) / rx, (-(X - q[0]) * su + (Y - q[1]) * cu) / ry; an = np.arctan2(ev, eu); rr = np.hypot(eu, ev); lob = 1 + .075 * (np.cos(an * 8 + .3) > .15)
    q4 = ((X - q[0] - 5 * cu) * cu + (Y - q[1]) * su) / rx; m = np.hypot(q4, ev) < lob; f.part(m, IRON, .22 - .16 * ev); m = rr < lob; f.part(m, IRON, .60 - .34 * eu * .6 - .30 * ev + .12 * (rr > .92)); f.flat((rr < .80), PIT[0]); f.ink((rr < .78) & (rr > .60), PIT, .45 + .4 * np.sin(an * 14 + p['sp']), 0)
    for n in range(11):                                                # teeth of the ring, inwards
        g = n * tau / 11 + .2; G = lambda r_, e: (q[0] + (rx * r_ * math.cos(g + e)) * cu - (ry * r_ * math.sin(g + e)) * su, q[1] + (rx * r_ * math.cos(g + e)) * su + (ry * r_ * math.sin(g + e)) * cu); f.slab([G(.88, -.21), G(.88, .21), G(.62, .05)], BONE, .84 - .20 * (math.cos(g) > .3))
    G2 = lambda r_, e: (q[0] - 1.4 + (rx * r_ * math.cos(e)) * cu - (ry * r_ * math.sin(e)) * su, q[1] + (rx * r_ * math.cos(e)) * su + (ry * r_ * math.sin(e)) * cu); bl = p['blur']
    for n in range(4):                                                 # the four blades, curved; when they run they leave the light behind
        g = p['sp'] + n * tau / 4; f.slab([G2(.16, g - 1.), G2(.36, g - .52), G2(.60, g - .20), G2(.66, g + .16), G2(.42, g + .22), G2(.16, g + 1.)], STEEL, .56 + .24 * math.sin(g + 2.4), line=PIT[0]); f.stroke([G2(.34, g - .46), G2(.60, g - .16), G2(.65, g + .12)], STEEL[4], .55)
        if bl > .1: f.glow(np.where((rr < .74) & (rr > .30) & (((an - g) % tau) > tau - 1.15 * bl) & (noise(rr * 11, an * 0, 4) > .42), (.25 + .6 * (((an - g) % tau) - tau + 1.15 * bl) / (1.15 * bl)) * bl, 0), COLD)
    f.orb(q[0] - 1.6, q[1], 2.9 * mw, 3.2 * mw, IRON, .02); f.stroke([(q[0] - 3.2, q[1] - .6), (q[0] - .2, q[1] + .8)], IRON[0], .6)
    if p['stuck'] > .05:                                               # the one that was too hard
        g = p['sp'] + .8; e = (q[0] - 2, q[1] + 1); L = 15; A, Z = (e[0] - math.cos(g) * L, e[1] - math.sin(g) * L), (e[0] + math.cos(g) * L, e[1] + math.sin(g) * L); m = tube([A, e, Z], (3, 2.4, 3), 30)[0]
        for k_, z_ in ((A, -1), (Z, 1)): m |= (np.hypot(X - k_[0] - math.sin(g) * 2.8, Y - k_[1] + math.cos(g) * 2.8) < 3.4) | (np.hypot(X - k_[0] + math.sin(g) * 2.8, Y - k_[1] - math.cos(g) * 2.8) < 3.4)
        f.part(m, BONE, relief(m, 4) + .08)
    if p['spill'] > .5:                                                # the dinner, on the floor
        k_ = p['spill']
        for x, w_, g in ((84, 16, .10), (101, 15, -.35), (93, 13, .5)): x0 = CX + x + 8 * k_; y0 = GROUND - 4; m = tube([(x0 - w_ / 2, y0 - math.sin(g) * 4), (x0 + w_ / 2, y0 + math.sin(g) * 4)], (2.2, 2.2), 14)[0]; m |= (np.hypot(X - x0 + w_ / 2, np.abs(Y - y0 + math.sin(g) * 4) - 1.6) < 2.5) | (np.hypot(X - x0 - w_ / 2, np.abs(Y - y0 - math.sin(g) * 4) - 1.6) < 2.5); f.part(m, BONE, relief(m, 3) + .04)
        q = (CX + 108 + 14 * k_, GROUND - 7); f.orb(q[0], q[1], 7, 6.6, BONE, .06); [f.flat(np.hypot((X - q[0] - u) / 2, (Y - q[1] + .4) / 2.4) < 1, PIT[0]) for u in (-4, 1.4)]
    f.p = p; f.maw = T((-21 - th, -22 + th * .10)); return f
def flour(f, k, n=7, r=9.):                                          # what it leaves of what goes in
    x, y = f.maw; f.smoke([(x - 6 - (5 + r * .5) * (j % 4) - 5 * k + 2 * math.sin(j * 2.1), min(GROUND - 3, y + 3 + 3.4 * j * (.4 + k)), (1.6 + .5 * ((j * 3) % 4)) * (1 + .5 * k) * r / 9, .96) for j in range(n)], FLOUR, seed=4)
def chips(f, x, y, k, n=9):                                         # small bits of bone, that fly
    for j in range(n): a = 2.2 + j * .52; d = (16 + 6 * (j % 3)) * (.7 + .8 * k); u, v = x + math.cos(a) * d, y - math.sin(a) * d * .8 + 15 * k * k; z = min(v, GROUND - 1.6); f.part((np.abs(X - u) * .8 + np.abs(Y - z) < 2.4 - .5 * (j % 2)), BONE, np.full((H, W), .62 + .1 * (j % 3)))
def idle(i):
    t, b, l, l2, l3 = sway(i); q = lambda k: 3.4 * max(0, math.sin(tau * (2 * t + k)))      # one turn of the crank in each breath: it chews even when there is nothing
    return figure(hip=(2 + .7 * l, -27 - 1.2 * b), tl=.025 * l2, sq=1 + .012 * b, cr=.9 - tau * t, sp=.4 - tau * t / 2 - .0, bn=(q(.1) * .7, q(.35) * .7, q(.2) * .4, q(.5), 0.), eyes={9: .5, 10: .08, 11: .5}.get(i, .92), brow=.6 + .15 * l3, look=(-1.5, .5), maw=1 + .025 * math.sin(tau * 2 * t), late=.8 * l3)
ZERO = idle(0).p
SPIN = lambda n: dict(cr=.9 - n * 1.25, sp=.4 - n * .85)
AT = steps(ZERO, None, dict(hip=(5, -23), tl=.08, sq=.96, bn=(0, 0, 0, 0, 0.), brow=.9, late=1., **SPIN(1)), dict(hip=(11, -18), tl=.22, sq=.92, late=3., brow=1.1, eyes=.7, maw=.94, blur=.3, bn=(1, 1, 0, 0, 0.), **SPIN(2.4)), dict(hip=(13, -15), tl=.34, sq=.90, late=5., eyes=.6, maw=.92, blur=.7, **SPIN(4.2)), dict(hip=(-26, -42), tl=-.34, sq=1.06, foot=(-10, -13, .35), late=-7., eyes=1.1, brow=1.1, maw=1.12, thrust=7., blur=.9, bn=(5, 7, 5, 9, 0.), **SPIN(6.4)), dict(hip=(-43, -23), tl=-.52, sq=.94, foot=(-40, 0, 0.), late=-9., maw=1.28, thrust=14., blur=1., bn=(9, 10, 8, 12, 0.), eyes=.75, brow=1.4, **SPIN(9)), dict(hip=(-42, -21), tl=-.47, late=-6., maw=1.20, thrust=11., bn=(3, 4, 3, 5, 0.), **SPIN(12)), dict(hip=(-32, -27), tl=-.12, sq=1.02, foot=(-34, 0, 0.), late=2., maw=1.02, thrust=2., blur=.5, bn=(0, 1, 0, 0, 0.), brow=.9, eyes=.9, **SPIN(13.6)), dict(hip=(-14, -33), tl=.08, sq=1.04, foot=(-14, -7, -.1), late=2., maw=1., thrust=0., blur=.2, bn=(3, 4, 2, 5, 0.), **SPIN(14.6)), dict(hip=(1, -24), tl=.03, sq=.97, foot=(0, 0, 0.), late=-1., blur=0., bn=(1, 0, 1, 0, 0.), brow=.7, cr=.9 - tau * 2.95, sp=.4 - tau * 2.0))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 2, GROUND - 1, 6, 18, .8, 3)
    if i in (5, 6): x, y = f.maw; f.glow(blast(x - 14, y + 4, 21 - 8 * (i - 5), 1. - .3 * (i - 5), 3 + i) * ~f.solid, COLD); chips(f, x - 6, y, .35 + .6 * (i - 5)); flour(f, .4 + .8 * (i - 5), 7, 12); dust(f, CX - 40, GROUND - 1, 6, 24, .8 - .3 * (i - 5), 4)
    if i == 7: flour(f, 1.4, 5, 7)
    return f
CT = steps(ZERO, None, dict(hip=(2, -24), tl=.03, sq=.97, brow=.9, blur=.15, **SPIN(1.4)), dict(hip=(3, -21), tl=.06, sq=.95, blur=.35, bn=(2, 1, 1, 1, 0.), **SPIN(3.4)), dict(hip=(0, -24), tl=-.04, sq=.98, blur=.55, bn=(4, 5, 2, 6, 0.), eyes=1., **SPIN(6)), dict(hip=(3, -31), tl=.05, sq=1.04, blur=.8, bn=(8, 9, 5, 11, 0.), eyes=1.1, brow=1.1, maw=1.08, late=2., **SPIN(9.2)), dict(hip=(0, -32), tl=-.05, blur=1., bn=(11, 8, 9, 15, 0.), late=-2., maw=1.12, **SPIN(13)), dict(hip=(4, -33), tl=.06, bn=(9, 12, 6, 11, 0.), late=2.4, **SPIN(17)), dict(hip=(0, -32), tl=-.06, bn=(12, 9, 10, 16, 0.), late=-2.4, **SPIN(21)), dict(hip=(3, -31), tl=.04, blur=.9, bn=(7, 9, 5, 10, 0.), late=1.6, **SPIN(24.6)), dict(hip=(1, -29), tl=-.03, blur=.5, sq=1.02, bn=(3, 4, 3, 6, 0.), maw=1.04, late=-1., **SPIN(27)), dict(hip=(2, -26), tl=.01, blur=.2, sq=.99, bn=(0, 1, 0, 1, 0.), maw=1., late=.4, brow=.7, eyes=.92, **SPIN(28.6)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # what it stirs up: a whirl that climbs round it, behind
        k = i - 3; x0, y0 = CX + 6, GROUND - 6
        for n in range(4):
            y1 = y0 - 14 - 23 * n; rx, ry = 34 + 7 * n + 3 * min(k, 3), 6.5 + 1.6 * n; e = np.hypot((X - x0) / rx, (Y - y1) / ry); an = (np.arctan2((Y - y1) / ry, (X - x0) / rx) + k * 1.35 + n * 1.1) % tau; g = 1 - .16 * abs(k - 3)
            f.glow(np.where((np.abs(e - 1) < .05 + .035 * (an / tau)) & (an < 3.9) & (noise(an * 5, e * 30, 9) > .22) & ~f.solid & (Y < GROUND), (.18 + .74 * an / 3.9) * g, 0), COLD)
        if k < 6: chips(f, CX + 6, GROUND - 84, .55 + .1 * (k % 3), 5); dust(f, CX + 2, GROUND - 1, 7, 30, .8, i)
    return f
HT = steps(ZERO, dict(hip=(11, -27), tl=.34, sq=.97, foot=(3, 0, .0), late=7., eyes=.2, brow=-.5, bn=(7, 12, 9, 14, 0.), maw=1.1, cr=1.6, sp=.9), dict(hip=(16, -28), tl=.44, foot=(6, -2, .16), late=9., eyes=.14, bn=(12, 19, 14, 22, 0.), cr=2.2, sp=1.3), dict(hip=(14, -21), tl=.10, sq=.93, foot=(12, 0, 0.), late=-4., eyes=.6, brow=.3, bn=(6, 9, 6, 9, 0.), maw=1., cr=1.8), dict(hip=(8, -25), tl=-.10, sq=.98, foot=(11, 0, 0.), late=-3., eyes=.85, brow=1.2, bn=(0, 1, 0, 0, 0.), cr=1.2, sp=.8), dict(hip=(5, -31), tl=.05, sq=1.03, foot=(5, -5, 0.), late=2., bn=(3, 3, 2, 4, 0.), cr=1.), dict(hip=(2, -25), tl=.01, sq=.98, foot=(0, 0, 0.), late=-.6, eyes=.92, brow=.8, bn=(0, 0, 0, 0, 0.), cr=.95, sp=.5), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i < 3: chips(f, f.maw[0] + 4, f.maw[1], .3 + .4 * i, 6)
    return f
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(hip=(12, -23), tl=.08, sq=.95, foot=(10, 0, 0.), late=-2., eyes=1.15, brow=-.6, bn=(0, 0, 0, 0, 0.), stuck=1., sp=-.4, cr=.4, maw=1.12), dict(tl=-.09, hip=(9, -24), sp=.1, cr=1.0, maw=1.16, late=3., bn=(3, 4, 2, 5, 0.)), dict(tl=.12, hip=(12, -23), sp=-.35, cr=.3, late=-3., bn=(5, 7, 5, 9, 0.)), dict(tl=-.14, hip=(10, -26), sp=.35, cr=2.4, late=4., maw=1.2, bn=(8, 9, 7, 13, 0.), eyes=1.2), dict(tl=.62, hip=(20, -26), foot=(12, 0, .2), sq=1., cr=4.2, sp=.0, late=8., maw=1.1, bn=(4, 9, 6, 9, 0.), brow=-.9), dict(tl=1.24, hip=(24, -18), foot=(8, -7, .9), cr=4.7, late=3., spill=.4, sq=.97, maw=1.06, eyes=.8), dict(tl=1.40, hip=(24, -15), foot=(1, -10, 1.35), cr=4.4, late=-1., spill=1., sq=.94, maw=1., eyes=.55), dict(tl=1.36, hip=(24, -16), spill=1.1, sq=.96, eyes=.35, late=0.), dict(tl=1.37, spill=1.1, eyes=.06))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (3, 5): x, y = f.maw; sparks(f, [(x - 8 + 22 * math.cos(n * .8 + 1.4), y + 20 * math.sin(n * .8 + 1.4), 1.2) for n in range(6)], COLD)
    if i in (7, 8): dust(f, CX + 44, GROUND - 1, 10, 44, 1.2 if i == 7 else .7, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'ironcentipede', COLD, BONE
