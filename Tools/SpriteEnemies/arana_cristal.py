"""Araña de Cristal: a chandelier (in Spanish, a «spider») that got tired of hanging. The candles are still on her knees."""
import kit; CANVAS = (292, 176, 176, 154); kit.canvas(*CANVAS)
from kit import *
ICE = ramp('16204a', '34559a', '6c9fd8', 'aadcf2', 'dff8fc', 'ffffff'); COPPER = ramp('1a0b16', '4a1f2e', '8c4636', 'c98650', 'f3cc8c', 'fff2cc'); WAX = ramp('5a4658', 'a88a92', 'e2ccc0', 'fff8ec'); PRISM = ramp('4a2468', '9a52b4', 'ee9ad6', 'ffdcf0'); NIGHT = ramp('0a0a20', '181a3c'); PLASTER = ramp('4c4660', '8a8294', 'c4bcbc', 'ece6da')
PALETTE = ICE + COPPER + WAX + PRISM + NIGHT + PLASTER
#  b: how the body is moved and turned; L, R: feet of each side, from the front one to the back one (x, lift); kl, kr: how much higher each knee goes; fl: how alive each flame is (left 3, right 3); wind: where the flames lean; hang: how the drops swing; chain: how the broken chain falls (its middle, its end); drops: loose crystals in the air (x, y, turn, size); gleam: a light that crosses the glass; eyes; look
BASE = dict(b=(0., 0., 0.), L=((-21., 0.), (-36., 0.), (-50., 0.)), R=((21., 0.), (35., 0.), (49., 0.)), kl=(0., 0., 0.), kr=(0., 0., 0.), fl=(.8, .8, .8, .8, .8, .8), wind=0., hang=0., chain=((7., -99.), (20., -99.), (27., -86.)), drops=(), gleam=0., eyes=.85, brow=.4, look=0., t=0., jaw=0., burn=(), ember=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['b']; B = about((0, -46), br, (bx, by)); Q = lambda *L: [(CX + q[0], min(GROUND, GROUND + q[1])) + tuple(q[2:]) for q in map(B, L)]; t, hg, wd = p['t'], p['hang'], p['wind']; flames = []
    def drop(x, y, a, k=1., r=ICE):                                # a cut tear of glass: two faces and an edge of light
        c, s = math.cos(a), math.sin(a); V = lambda u, v: (x + (u * c - v * s) * k, y + (u * s + v * c) * k); f.slab([V(0, 0), V(-2.3, 5.4), V(0, 9.4), V(2.3, 5.4)], r, .62); f.flat(poly([V(0, 0), V(2.3, 5.4), V(0, 9.4)]), r[2]); f.flat(poly([V(0, 1.4), V(-1.5, 5.2), V(-.2, 5.6)]), r[-1])
    def beads(P_, n, z, r=ICE, lo=0.):
        for k in range(n): q = curve(P_, (k + .5) / n); f.orb(q[0], q[1], z, z, r, lo + .10 * (k % 2))
    def leg(sg, root, ft, up, n, lo):                              # a wrought arm: it leaves in a scroll, breaks at the knee, and there is the candle
        a = Q(root)[0]; b = (CX + ft[0], GROUND - .8 - ft[1]); w = (6, 16, 25)[n]; k = (CX + bx * .5 + ft[0] * .5 + sg * (15.5, 20, 24)[n], min(GROUND - 14, a[1] - (-4, 7, 17)[n] + ft[1] * -.15) - up)
        m = ((a[0] + k[0]) / 2, max(a[1], k[1]) + (3.4, 4, 3)[n]); s = (k[0] + (b[0] - k[0]) * .30 + sg * (3.2, 3.6, 4.2)[n], k[1] + (b[1] - k[1]) * .38); s2 = (k[0] + (b[0] - k[0]) * .72 + sg * .6, k[1] + (b[1] - k[1]) * .74)
        f.limb([a, m, k], (2.2, 1.7, 1.9), COPPER, lo, n=36); f.limb([k, s, s2, b], (1.9, 2.4, 1.4, .8), COPPER, lo + .02, n=46)
        q = curve([k, s, s2, b], .34); f.form([(q[0] - sg * 1, q[1] - 3.6), (q[0] + sg * 3.6, q[1] - 5.4, 1), (q[0] + sg * 3, q[1] + .6), (q[0] - sg * .8, q[1] + 2.4)], COPPER, 2, lo + .12)          # a leaf of metal on the shin
        f.orb(b[0], min(GROUND - 1.6, b[1] - .4), 1.9, 1.5, COPPER, lo + .1); q = curve([a, m, k], .55); f.orb(q[0], q[1] + .4, 2.3, 2.3, COPPER, lo + .1)
        d0 = (k[0] + sg * 4.4, k[1] + 1); f.stroke([d0, (d0[0] + 2 * hg, d0[1] + 4)], ICE[3], .6, np.ones((H, W), bool)); f.norim |= np.abs(X - d0[0] - hg) < 1.6 + abs(hg); drop(d0[0] + 2 * hg, d0[1] + 3.6, -.35 * hg, (.72, .9, 1.)[n], PRISM if n == 1 else ICE)
        # saucer, cup, candle, flame
        y = k[1] - 1.6; f.form([(k[0] - 5.6, y - 2.2), (k[0], y - 1.4), (k[0] + 5.6, y - 2.2), (k[0] + 3, y + .8), (k[0] - 3, y + .8)], COPPER, 2, lo + .16); h = (8, 9.4, 11)[n]; tl = wd * .8; WL = WAX[1]
        f.form([(k[0] - 2.5, y - 2.4), (k[0] - 2.5 + tl, y - 2 - h), (k[0] + tl, y - 2.8 - h), (k[0] + 2.5 + tl, y - 2 - h), (k[0] + 2.5, y - 2.4), (k[0], y - 1.8)], WAX, 2.4, lo * .5 + .16)
        f.limb([(k[0] - 2 + tl, y - 2 - h), (k[0] - 2.4, y - h * .45 - 1)], (1., 1.2), WAX, lo * .5 + .3, line=WL, n=10); f.limb([(k[0] + 1.6 + tl, y - 2 - h), (k[0] + 1.8, y - h * .7)], (.9, 1.), WAX, lo * .5 + .14, line=WL, n=10)
        flames.append((k[0] + tl, y - 2.6 - h, p['fl'][n + (3 if sg > 0 else 0)], n))
    ring_y = -52
    # the broken chain, with a bit of ceiling at the end
    C = Q((1, -84), *p['chain'])
    for k in range(9):
        q, z = curve(C, k / 9 + .03), curve(C, k / 9 + .10); a = math.atan2(z[1] - q[1], z[0] - q[0]); c, s = math.cos(a), math.sin(a); u = (X - q[0]) * c + (Y - q[1]) * s; v = -(X - q[0]) * s + (Y - q[1]) * c; w2 = 2. if k % 2 else 1.1; d = np.hypot(u / 3., v / w2); m = d < 1
        f.part(m, COPPER, .55 - .2 * v / w2); 
        if k % 2: f.flat(d < .42, COPPER[0])
    e, e0 = C[-1], curve(C, .92); a = math.atan2(e[1] - e0[1], e[0] - e0[0]) - math.pi / 2; V = lambda *L_: [(e[0] + u * math.cos(a) - v * math.sin(a), e[1] + u * math.sin(a) + v * math.cos(a)) + z for u, v, *z in [(q[0], q[1], *([(1,)] if len(q) > 2 else [()])) for q in L_] for z in [z[0]]]
    f.form(V((-2, -1), (-6, .4), (-9.6, 4), (-10, 7, 1), (-6, 6.4), (-4, 10, 1), (-.6, 7), (2.4, 9, 1), (5.4, 6), (8.4, 8.4, 1), (9.4, 4), (6, .4), (2, -1)), PLASTER, 4, .10, .1); f.stroke(V((-8, 4.4), (-3, 2.8), (3, 2.8), (8, 4.4)), PLASTER[1], .7); [f.stroke(V((x, -.2), (x * 1.8, 2.4)), PLASTER[1], .5) for x in (-3, 0, 3)]
    # legs of the far side go behind the glass
    for n in (2, 1): leg(-1, ((-19, -46), (-18, -49), (-17, -52))[n], p['L'][n], p['kl'][n], n, (.04, -.04, -.12)[n]); leg(1, ((19, -46), (18, -49), (17, -52))[n], p['R'][n], p['kr'][n], n, (-.02, -.10, -.18)[n])
    # the tent of beads, from the crown to the ring
    tent = [(-4, -80), (-6, -72), (-11, -62), (-19, -53), (0, -49), (19, -53), (11, -62), (6, -72), (4, -80)]; m = f.form(Q(*tent), ICE, 8, .02); o = Q((0, -80))[0]; c, s = math.cos(-br), math.sin(-br); u = (X - o[0]) * c - (Y - o[1]) * s; v = (X - o[0]) * s + (Y - o[1]) * c
    wv = np.interp(v, [0, 8, 18, 27, 31], [4, 6, 11, 19, 20]); lon = np.arcsin(np.clip(u / wv, -.999, .999)); col = lon / math.pi * 9 + .5; fr = np.abs(col - np.floor(col) - .5); row = np.floor(v / 2.6 + (np.floor(col) % 2) * .5)
    f.flat(m & (fr > .34), ICE[0]); f.flat(m & (fr > .24) & (fr <= .34) & (u > 0), ICE[1]); f.flat(m & ((v / 2.6 + (np.floor(col) % 2) * .5) % 1 < .30) & (fr <= .34), ICE[1]); f.flat(m & ((v / 2.6 + (np.floor(col) % 2) * .5) % 1 > .62) & (fr < .16) & (u < 4), ICE[5])
    f.flat(m & (row.astype(int) % 5 == 2) & (np.floor(col).astype(int) % 3 == 1) & (fr <= .30), PRISM[2])
    # crown
    f.form(Q((-7, -78), (-9, -84, 1), (-4.6, -81.6), (0, -87, 1), (4.6, -81.6), (9, -84, 1), (7, -78), (0, -76.4)), COPPER, 3, .10); f.orb(*Q((0, -80.6))[0][:2], 1.7, 1.7, PRISM, .2)
    # the bowl: her belly and her face, all cut in lozenges
    bowl = [(-20, -51), (-21, -45), (-19, -34), (-12, -25.6), (0, -22), (12, -25.6), (19, -34), (21, -45), (20, -51), (0, -48)]; m = f.form(Q(*bowl), ICE, 10, .0); wv = np.interp(v, [29, 35, 46, 54.4, 58.4], [20, 21, 19, 12, 4]); lon = np.arcsin(np.clip(u / wv, -.999, .999)); a = lon / math.pi * 5.6; b_ = (v - 31) / 9.
    i_, j_ = np.floor(a + b_), np.floor(a - b_); fa, fb = (a + b_) - i_, (a - b_) - j_; lit = .66 - .20 * np.sin(lon) - .14 * (v - 38) / 14 + .26 * (np.modf(np.abs(np.sin(i_ * 12.9 + j_ * 78.2) * 43758.5))[0] - .5); face = np.where(fa + fb > 1, .10, -.08); f.ink(m, ICE, lit + face, .3)
    f.flat(m & ((np.minimum(fa, fb) < .10)), ICE[1]); f.flat(m & (fa > .8) & (fb > .8), ICE[5]); f.flat(m & ((i_ * 3 + j_ * 5).astype(int) % 7 == 1) & (fa + fb < 1) & (np.minimum(fa, fb) > .13), PRISM[2])
    g = p['gleam']
    if g: f.flat(m & (np.abs(u * .8 + (v - 40) * .6 - g) < 1.7), ICE[5])
    # the ring that holds it all, with her small eyes set in it
    f.form(Q((-21.4, -56), (-10, -53), (0, -52.2), (10, -53), (21.4, -56), (22, -52), (11, -48.6), (0, -47.4), (-11, -48.6), (-22, -52)), COPPER, 3, .08); f.stroke(Q((-20, -53.6), (-10, -50.8), (0, -50), (10, -50.8), (20, -53.6)), COPPER[4], .5)
    lk = p['look']
    for x, y in ((-15.6, -52.4), (-8, -50.8), (4, -50.2), (12, -51.4)): q = Q((x + lk * .4, y))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 2.1, NIGHT[0]); f.eye(q[0], q[1], 1.5, 1.5, FIRE, p['eyes'], 0, NIGHT[0])
    # her two big eyes, a flame in each
    for x, w, sg in ((-10.4, 4.7, 1), (3.4, 5.4, -1)):
        q = Q((x + lk, -36.4))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.5), (Y - q[1]) / 6.1) < 1) & m, NIGHT[0]); f.flat((np.hypot((X - q[0]) / (w + 1.5), (Y - q[1]) / 6.1) < 1) & (np.hypot((X - q[0]) / (w + .6), (Y - q[1]) / 5.2) >= 1) & m, NIGHT[1]); f.eye(q[0], q[1] + .4, w, 4.6, FIRE, p['eyes'], (.30 * p['brow']) * sg + br * .8, NIGHT[0], look=(-1.4 + lk * .5, .8), cut=m)
        if p['eyes'] > .3: f.flat((np.abs(X - q[0] + 1.5 - lk * .5) < .8) & (np.abs(Y - q[1] - .8) < 2.2 * min(1, p['eyes'])) & m, NIGHT[0])
        b0 = 1.5 * p['brow']; f.form(Q((x + lk - 6.6 * sg, -43.4 - b0 * .3), (x + lk + 5.6 * sg, -41 + b0), (x + lk + 5.2 * sg, -39 + b0), (x + lk - 6.8 * sg, -41.6 - b0 * .3)), COPPER, 2, .1)
    # her mouth is the end of the lamp: two long prisms for fangs and the last drop between them
    j = p['jaw']; q = Q((-3, -25.4))[0]; f.orb(q[0], q[1], 7., 3., COPPER, .04, rot=br)
    for x, sg in ((-8.4, -1), (2.4, 1)): q = Q((x, -25.4))[0]; drop(q[0] + sg * j * 2, q[1], br + sg * .10 - sg * -.4 * j + .2 * hg * .3, 1.3)
    q = Q((-3, -22.4))[0]; f.orb(q[0], q[1] + .4, 2.4, 2.2, PRISM, .14); drop(q[0] + .6 * hg, q[1] + 2.4, br - .3 * hg, .8)
    # garlands of beads, from the ring to the knees that are behind
    for sg, A in ((-1, p['kl']), (1, p['kr'])):
        F = [q for q in flames if (q[0] < CX + bx) == (sg < 0)]; a, (x, y) = Q((20 * sg, -53.4))[0], F[0][:2]; y += 16; beads([a, ((a[0] + x) / 2 + hg, max(a[1], y) + 6), (x, y)], 7, 1.35, ICE, .06)
    leg(-1, (-19, -46), p['L'][0], p['kl'][0], 0, .06); leg(1, (19, -46), p['R'][0], p['kr'][0], 0, -.02)
    for x, y, a, k in p['drops']: drop(CX + x, min(GROUND - (5 if abs(math.sin(a)) < .5 else 2) * k, GROUND + y) - 3 * k, a, k, PRISM if int(k * 100) % 2 else ICE)
    for x, y, k, n in flames:
        if k > .08: f.glow(tongue(x, y + .6, 12.5 * k + 1.5, 3.3 * (.5 + .5 * min(1.3, k)), bend=3.4 * wd * k - .6, t=t + n * .37 + (.2 if x > CX else 0)) * (~f.solid), FIRE)
        elif k < 0: f.smoke([(x + 1.6 * math.sin(z * 1.7 + t * 9), y - 3 - 4.6 * z, 1.5 + .5 * z, .9) for z in range(3)], SMOKE, seed=n)
        f.flat((np.abs(X - x) < .6) & (Y > y - 1) & (Y < y + 1), COPPER[0])
    f.p = p; f.flames = flames; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); fl = tuple(.82 + .13 * math.sin(tau * (4 * t + n * .29)) for n in range(6)); dr = max(0, math.sin(tau * 3 * t)) if .30 < t < .84 else 0          # it breathes like a lamp in a draught, and drums on the floor with one foot
    return figure(b=(.6 * l, 1.2 * b, .022 * l2), kl=(.8 * b, .5 * b, .6 * l), kr=(.6 * b, .5 * l, .6 * l2), L=((-21 - 1.5 * dr, 6 * dr), (-36, 0), (-50, 0)), fl=fl, wind=.35 * l2, hang=.55 * l3, chain=((7 + .5 * l2, -99 + .5 * b), (20 + 1.2 * l3, -99 + .8 * l2), (27 + 2.2 * l3, -86 + .8 * l3)), t=4 * t, gleam=-22 + 88 * (t - .5) if .5 < t < .98 else 0, eyes={5: .4, 6: .08, 7: .5}.get(i, .85), look=-1.2 * min(1, max(0, 6 * (t - .35))) * (t < .8))
def step_(*a): return tuple((x, y) for x, y in a)
AT = steps(BASE, None,
    dict(b=(5, 6, .05), kl=(3, 2, 1), kr=(3, 2, 1), wind=.4, hang=-.6, brow=.8, fl=(.7,) * 6, chain=((7, -98), (21, -95), (30, -81)), t=.3),
    dict(b=(10, 13, .10), kl=(6, 5, 3), kr=(7, 6, 4), wind=.2, hang=.5, brow=1.2, eyes=.7, fl=(.55,) * 6, chain=((9, -98), (24, -94), (32, -78)), t=.6),
    dict(b=(14, 17, .16), kl=(9, 8, 6), kr=(10, 9, 7), wind=-.6, hang=1., brow=1.4, eyes=.6, fl=(.45,) * 6, jaw=.3, chain=((10, -97), (26, -91), (35, -74)), t=.9),
    dict(b=(-30, -30, -.24), L=((-52, 36), (-71, 44), (-85, 56)), R=((-8, 17), (9, 8), (27, 6)), kl=(0, 0, 0), kr=(0, 0, 0), wind=1.5, hang=1.8, brow=1.2, eyes=1.1, fl=(1.1,) * 6, jaw=.8, chain=((14, -98), (28, -100), (42, -96)), t=.2),
    dict(b=(-52, 15, -.03), L=((-76, 0), (-94, 0), (-109, 0)), R=((-29, 0), (-12, 0), (3, 0)), kl=(8, 7, 6), kr=(8, 7, 6), wind=-.8, hang=-1.6, fl=(1.35, 1.2, 1.3, 1.25, 1.3, 1.2), jaw=1., eyes=1.15, chain=((4, -100), (8, -108), (18, -112)), drops=((-108, -20, 2.2, 1.), (-94, -44, 1.2, .8), (-76, -62, .3, .9), (-34, -60, -.4, .7), (-14, -42, -1.1, .9), (-116, -6, 1.6, .7)), t=.5),
    dict(b=(-52, 11, .03), wind=.4, hang=.9, fl=(1., .9, 1., .95, 1., .9), jaw=.6, chain=((7, -98), (20, -92), (28, -76)), drops=((-122, -26, 3.2, 1.), (-106, -58, 2.2, .8), (-80, -80, 1.1, .9), (-26, -76, -1.3, .7), (2, -50, -2.1, .9), (-130, -4, 1.6, .7)), t=.8),
    dict(b=(-40, 0, .08), L=((-62, 0), (-84, 7), (-100, 0)), R=((-19, 5), (-2, 0), (9, 0)), kl=(2, 2, 2), kr=(2, 2, 2), wind=-.9, hang=-.8, brow=.8, eyes=.9, fl=(.8,) * 6, jaw=.2, chain=((6, -99), (18, -97), (24, -83)), drops=((-130, -10, 4.2, 1.), (-114, -40, 3.2, .8), (-80, -58, 2.1, .9), (-20, -52, -2.3, .7), (12, -22, -3.1, .9)), t=.1),
    dict(b=(-22, -1, .05), L=((-44, 5), (-58, 0), (-80, 6)), R=((-2, 0), (16, 6), (28, 0)), kl=(0, 0, 0), kr=(0, 0, 0), wind=-.7, hang=.5, brow=.5, eyes=.85, chain=((7, -99), (19, -98), (25, -85)), drops=((-133, -1, 1.6, 1.), (-120, -6, 4.5, .8), (-80, -14, 3.1, .9), (-14, -10, -3.3, .7), (14, -1, 1.6, .9)), t=.4),
    dict(b=(-6, 0, .02), L=((-27, 0), (-41, 4), (-54, 0)), R=((15, 5), (30, 0), (44, 4)), wind=-.3, hang=-.3, brow=.4, jaw=0., chain=((7, -99), (20, -99), (26, -86)), drops=(), t=.7))
def shards(f, i): sparks(f, [(CX - 52 + (30 + 13 * (i - 4)) * math.cos(k * .7 + .2) * 1.4, GROUND - 14 - (24 + 13 * (i - 4)) * abs(math.sin(k * .7 + .2)), 1.3 if k % 2 else .8) for k in range(10)], PRISM + ICE[-1:])
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.glow(tube([(CX - 6 + 11 * k, GROUND - 48 - 7 * k), (CX - 1 + 11 * k, GROUND - 26 - 5 * k), (CX + 2 + 10 * k, GROUND - 7)], (.3, 1.2, .3), 24)[0] * .75 * (~f.solid), ICE[1:]) for k in range(-1, 4)]
    if i == 5: f.glow(blast(CX - 56, GROUND - 5, 38, .95, 5, .48) * (~f.solid) * (Y < GROUND + 1), ICE[1:]); dust(f, CX - 52, GROUND - 1, 10, 56, 1., 2); shards(f, i)
    if i == 6: dust(f, CX - 52, GROUND - 2, 10, 64, .75, 2); shards(f, i)
    return f
LAMP = lambda k, n=0.: tuple(k + .10 * math.sin(j * 2.3 + n) for j in range(6))
CT = steps(BASE, None,
    dict(b=(0, 4, .02), kl=(2, 2, 2), kr=(2, 2, 2), fl=(.45,) * 6, eyes=.6, brow=.2, hang=.4, t=.2),
    dict(b=(0, 9, .03), kl=(5, 5, 4), kr=(5, 5, 4), fl=(.18,) * 6, eyes=.3, wind=.3, hang=-.3, brow=0., chain=((8, -98), (22, -95), (30, -80)), t=.5),
    dict(b=(0, 12, -.03), kl=(7, 6, 5), kr=(7, 6, 5), fl=(-1.,) * 6, eyes=.10, hang=.2, t=.8, wind=0.),
    dict(b=(0, -6, 0.), kl=(-3, -2, 0), kr=(-3, -2, 0), fl=LAMP(1.75), eyes=1.2, jaw=.6, brow=-.5, hang=-.9, chain=((5, -101), (15, -106), (25, -101)), t=.1, gleam=-14.),
    dict(b=(0, -8, .02), fl=LAMP(1.6, 1.), hang=.8, chain=((6, -101), (18, -103), (27, -93)), t=.35, gleam=-4.),
    dict(b=(0, -7, -.02), fl=LAMP(1.65, 2.), hang=-.6, chain=((6, -100), (19, -101), (27, -89)), t=.6, gleam=6.),
    dict(b=(0, -7, .02), fl=LAMP(1.55, 3.), hang=.5, t=.85, gleam=16., chain=((7, -99), (20, -100), (28, -87))),
    dict(b=(0, -5, 0.), fl=LAMP(1.4, 4.), hang=-.4, t=.1, jaw=.3, eyes=1.05, brow=0., gleam=0),
    dict(b=(0, -2, .01), kl=(-1, 0, 0), kr=(-1, 0, 0), fl=LAMP(1.15, 5.), hang=.3, t=.35, jaw=.1, eyes=.95, brow=.2),
    dict(b=(0, 1, 0.), kl=(0, 0, 0), kr=(0, 0, 0), fl=LAMP(.95, 6.), hang=-.15, t=.6, jaw=0., eyes=.9, brow=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # every flame flares into a star, and the light goes through the glass and comes out in coloured pieces
        k = (1., .9, .95, .75, .5)[i - 4]; cy = GROUND - 56; hot = np.zeros((H, W)); air = (~f.solid) & (~f.lit)
        for x, y, q, n in f.flames:
            dx, dy = np.abs(X - x), np.abs(Y - y + 7); L = (12, 15, 19)[n] * k; hot = np.maximum(hot, np.where((dy < .6) & (dx < L), 1. - dx / L * .75, 0)); hot = np.maximum(hot, np.where((dx < .6) & (dy < L * 1.15), 1. - dy / L * .7, 0)); hot = np.maximum(hot, np.where((dx + dy < L * .55) & CHECK, .3, 0))
        f.glow(hot * air, FIRE); hot = np.zeros((H, W))
        for n in range(16): a = n * 2.4 + i * .22; R = 44 + 9 * (n % 4) + 3 * (i - 4); x, y = CX + R * 1.12 * math.cos(a), cy + 4 + R * .92 * math.sin(a); z = (3.2 + n % 3) * k; hot = np.maximum(hot, np.where((np.abs(X - x) / .55 + np.abs(Y - y) < z) & (Y < GROUND - 2), .95 if (n + i) % 3 == 0 else .5, 0))
        f.glow(hot * (~f.solid) * (~f.lit), PRISM + ICE[-1:])
    return f
HT = steps(BASE,
    dict(b=(9, -4, .26), L=((-13, 12), (-29, 9), (-46, 0)), R=((28, 0), (42, 0), (55, 0)), kl=(3, 2, 0), wind=-1.2, hang=-2., fl=(.35, .4, .3, .5, .4, .5), eyes=.2, brow=-1., jaw=1., chain=((-2, -101), (4, -110), (16, -112)), drops=((-26, -52, 1., .8), (-34, -36, 2., .7)), t=.2),
    dict(b=(15, -3, .34), L=((-6, 16), (-22, 14), (-41, 3)), R=((34, 0), (47, 0), (59, 0)), wind=-1.5, hang=-1.4, fl=(.2, .3, .2, .35, .3, .35), chain=((0, -101), (10, -106), (23, -101)), drops=((-38, -58, 2.2, .8), (-46, -32, 3.2, .7), (-28, -66, 1.2, .6)), t=.45),
    dict(b=(13, 2, .06), L=((-10, 0), (-26, 0), (-41, 0)), kl=(2, 1, 0), kr=(1, 0, 0), wind=1., hang=1.6, fl=(.5,) * 6, eyes=.5, jaw=.4, chain=((9, -98), (24, -92), (32, -75)), drops=((-46, -40, 3.4, .8), (-54, -14, 4.4, .7), (-34, -48, 2.4, .6)), t=.7),
    dict(b=(9, 3, -.08), wind=-.4, hang=-1., fl=(.65,) * 6, eyes=.7, brow=1., jaw=.1, chain=((7, -99), (20, -97), (26, -82)), drops=((-50, -8, 1.5, .8), (-58, -1, 1.6, .7), (-38, -18, 3.6, .6)), t=.1),
    dict(b=(5, 1, .04), L=((-16, 4), (-31, 0), (-45, 0)), R=((26, 0), (41, 4), (54, 0)), kl=(0, 0, 0), kr=(0, 0, 0), wind=.2, hang=.6, fl=(.75,) * 6, chain=((7, -99), (21, -98), (28, -85)), drops=((-51, -1, 1.6, .8), (-58, -1, 1.6, .7), (-41, -1, 1.6, .6)), t=.4),
    dict(b=(2, 0, -.01), L=((-20, 0), (-35, 3), (-49, 0)), R=((22, 0), (36, 0), (50, 3)), wind=0., hang=-.2, fl=(.8,) * 6, brow=.5, eyes=.85, jaw=0., chain=BASE['chain'], drops=(), t=.7), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(b=(12, 0, .05), L=((-10, 0), (-26, 0), (-41, 0)), wind=.6, hang=1.2, fl=(-1., .5, .7, .6, -1., .7), eyes=1.1, brow=-1., jaw=.8, chain=((9, -98), (24, -92), (32, -75)), drops=(), t=.7),
    dict(b=(11, 3, -.09), L=((-14, 0), (-32, 0), (-49, 0)), R=((36, 0), (52, 0), (65, 0)), wind=-.3, hang=-.9, fl=(-1., -1., .6, .4, -1., .6), eyes=.9, chain=((8, -99), (21, -96), (27, -81)), t=.95),
    dict(b=(10, 7, .10), L=((-19, 0), (-40, 0), (-58, 0)), R=((40, 0), (58, 0), (72, 0)), kl=(-2, -4, -6), kr=(-2, -4, -6), hang=.8, fl=(-1., -1., -1., -1., -1., .6), eyes=.8, jaw=.5, chain=((9, -98), (24, -92), (31, -75)), t=.2),
    dict(b=(10, 20, -.04), L=((-26, 0), (-49, 0), (-68, 0)), R=((46, 0), (67, 0), (82, 0)), kl=(-2, -10, -19), kr=(-2, -10, -19), hang=-1.8, wind=0., fl=(-1., 0., 0., -1., 0., .9), eyes=1.15, jaw=1., chain=((5, -100), (12, -108), (24, -108)), drops=((-22, -34, 1., .9), (40, -38, -1., .9), (-8, -52, .3, .8), (30, -56, -.5, .7), (-36, -14, 1.5, .7), (58, -18, -1.4, .8)), t=.45),
    dict(b=(10, 19, .06), kl=(-4, -13, -23), kr=(-4, -13, -23), hang=1., fl=(0., 0., 0., 0., 0., .5), eyes=.7, jaw=.6, brow=-.6, chain=((10, -92), (24, -84), (33, -66)), drops=((-38, -40, 2., .9), (56, -44, -2., .9), (-20, -66, 1.3, .8), (42, -68, -1.5, .7), (-52, -8, 2.2, .7), (74, -10, -2.4, .8)), t=.7),
    dict(b=(10, 20, .10), hang=-.4, fl=(0., 0., 0., 0., 0., .25), eyes=.45, jaw=.3, chain=((13, -84), (26, -72), (36, -52)), drops=((-50, -14, 3.2, .9), (68, -16, -3.2, .9), (-30, -36, 2.3, .8), (54, -40, -2.5, .7), (-58, -1, 1.6, .7), (82, -1, 1.6, .8)), t=.95),
    dict(b=(10, 20, .12), hang=.1, fl=(0., 0., 0., 0., 0., -1.), eyes=.25, jaw=.1, chain=((14, -80), (27, -66), (37, -44)), drops=((-55, -1, 1.6, .9), (74, -1, 1.6, .9), (-36, -3, 3.3, .8), (62, -6, -3.5, .7), (-61, -1, 1.6, .7), (85, -1, 1.6, .8)), t=.2),
    dict(eyes=.10, hang=0., t=.45, drops=((-56, -1, 1.6, .9), (75, -1, 1.6, .9), (-38, -1, 1.6, .8), (64, -1, 1.6, .7), (-62, -1, 1.6, .7), (86, -1, 1.6, .8))), dict(eyes=0., fl=(0.,) * 6))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: dust(f, CX + 10, GROUND - 1, 9, 50, 1.1, 3); sparks(f, [(CX + 10 + 46 * math.cos(k * .7 + .3), GROUND - 10 - 34 * abs(math.sin(k * .7 + .3)), 1.3 if k % 2 else .8) for k in range(9)], PRISM + ICE[-1:])
    if i == 6: dust(f, CX + 10, GROUND - 2, 9, 58, .8, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'shard', FIRE, ICE
