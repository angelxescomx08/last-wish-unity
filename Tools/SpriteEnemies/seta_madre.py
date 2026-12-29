"""Seta Madre: eleven children and a cold. She holds the sneeze as long as she can, and then you had better not be in front."""
import kit; CANVAS = (280, 174, 170, 150); kit.canvas(*CANVAS)
from kit import *
CAP = ramp('260a28', '5e1c4c', 'a4386c', 'dd6a86', 'f9a99e', 'ffe4cc'); FLESH = ramp('392a3c', '7d6660', 'bda88a', 'e8dcb6', 'fffce8'); GILL = ramp('1a0a20', '43183a', '78345a', 'b46a80'); MOSS = ramp('10241e', '24502c', '4a8638', '92c04c', 'd2ec8c'); NOSE = ramp('5e1024', 'b82a34', 'f0604c', 'ffb090'); BLUSH = ramp('c87870', 'eaa48c'); DARK = ramp('160a1c', '3a1a34'); SPORE = ramp('33420e', '789a1e', 'c4e444', 'f4ffac', 'ffffff'); RAIN = ramp('1c3c78', '3f80c8', '86d0f0', 'e0fbff', 'ffffff'); FOGS = ramp('3c4a1a', '6c8428', 'a4bc44', 'd8ec84'); CLOUD = ramp('2c3454', '4c5a80', '7c90b4', 'b8cce0')
PALETTE = CAP + FLESH + GILL + MOSS + NOSE + BLUSH + DARK + FOGS + CLOUD
#  cap: how the hat is moved, its turn; flap: its brim (1 hangs, -1 lifts); open: how wide it is; kids: each child (x, hop, squash: 1 as it is, look); top: the one that lives on the hat (1 there, 0 no); nose, cheek, eyes, brow, jaw; frill: how the ring swings; sprout: new ones that come up; puff: snuffles
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., cap=(0., 0., .05), flap=0., open=1., jaw=.0, eyes=.80, brow=0., nose=0., cheek=0., frill=0., kids=((-35., 0., 1., 0.), (30., 0., 1., 0.), (41., 0., 1., 0.)), top=(0., 1.), sprout=0., gone_kids=0., t=0., look=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=62); P = lambda *L: [at(q) for q in L]; fr = p['frill']; ch = p['cheek']
    def kid(x, y, k, tall, sq_, lk, lo=0., seed=0):                # a small one: all hat and eyes
        w = 7.4 * k / max(.5, sq_) ** .5; h = tall * k * sq_; f.form([(x - 3.4 * k, y), (x - 4 * k, y - h * .5), (x - 3 * k, y - h), (x + 3 * k, y - h), (x + 4 * k, y - h * .5), (x + 3.6 * k, y), (x, y + .5)], FLESH, 3, lo + .04)
        f.form([(x - w, y - h + 1.4), (x - w * .86, y - h - 3.4 * k), (x - 2.4 * k, y - h - 7.6 * k * sq_), (x + .4, y - h - 9.4 * k * sq_), (x + 3 * k, y - h - 7.4 * k * sq_), (x + w * .9, y - h - 3 * k), (x + w, y - h + 1.6), (x + w * .4, y - h + .4), (x, y - h + 1.4), (x - w * .5, y - h + .4)], CAP, 4, lo + .06, .2, seed)
        for e in (-2., 1.4): q = x + (e + lk - .6) * k; f.flat(np.hypot((X - q) / 1.15, (Y - (y - h * .56)) / 1.7) < 1, DARK[0]); f.glow(np.where((np.abs(X - q + .5) < .55) & (np.abs(Y - y + h * .62) < .8), .8, 0), SPORE)
    C = at((0, -47)); cr = p['cap'][2] + p['lean'] * .011; cc, cs = math.cos(cr), math.sin(cr); fl, op = p['flap'], p['open']; ox, oy = C[0] + p['cap'][0], C[1] + p['cap'][1]; V = lambda *L: [(ox + q[0] * op * cc - q[1] * cs, min(GROUND + .4, oy + q[0] * op * cs + q[1] * cc)) + tuple(q[2:]) for q in L]
    # the children that are behind
    K = p['kids']; gk = p['gone_kids']
    if gk < 1:
        for (x, y, q, lk), k, tl, s in zip(K[1:], (.86, .66), (9, 12), (3, 5)): kid(CX + x, GROUND - y, k, tl, q, lk, -.06, s)
    # the under side of the hat: dark gills
    g = f.form(V((-45, 6 + 9 * fl), (-31, 9.6 + 5 * fl), (-15, 11 + 1 * fl), (0, 12), (16, 11 + 1 * fl), (32, 9.6 + 5 * fl), (46, 7 + 9 * fl), (30, -4), (0, -8), (-30, -4)), GILL, 6, -.08)
    for k in range(17): u = (k - 8) / 8.; f.stroke(V((u * 13, -2), (u * 30, 5 + 2 * abs(u) * (1 + fl)), (u * 45, 10.6 - 3.4 * abs(u) ** 3 + 9 * fl * abs(u) ** 2)), GILL[0] if k % 2 else GILL[3], .55, g)
    # the body: a pear that has carried many
    m = f.form(P((-14, -52), (-17 - ch, -42), (-19 - ch, -33), (-23, -22), (-28, -11), (-27, -3), (-19, .4), (0, .5), (19, .4), (27, -3), (28, -11), (23, -22), (19 + ch, -33), (17 + ch, -42), (14, -52)), FLESH, 12, .05, .10, 2)
    for a, b, c, d in ((-20, -17, -25, -4), (-10, -15, -13, -2), (3, -15, 4, -2), (14, -16, 18, -3), (21, -18, 25.6, -5)): f.stroke(P((a, b), ((a + c) / 2 + .6, (b + d) / 2), (c, d)), FLESH[1], .7, m); f.stroke(P((a + 1.6, b), ((a + c) / 2 + 2.2, (b + d) / 2), (c + 1.6, d)), FLESH[4], .5, m)
    # the torn cup she came out of, for slippers, and its moss
    f.form(P((-26, -12), (-31, -9, 1), (-30, -2), (-24, .5), (0, .5), (24, .5), (30, -2), (32, -10, 1), (26, -7), (21, -12, 1), (14, -5), (6, -9, 1), (-2, -4), (-10, -9, 1), (-16, -4.6), (-22, -12, 1)), GILL, 4, .16, .2, 6)
    for x, y in ((-28, -2), (-24, -1), (-19.6, -2.4), (-15, -.8), (14, -1), (19, -2.6), (24, -1), (28.6, -2)): q = P((x, y))[0]; f.orb(q[0], q[1], 3.2, 2.2, MOSS, .06, line=MOSS[0])
    # the ring: her apron, with a frill
    H_ = [(-28.6, -13.4), (-23, -10), (-17, -12.4), (-11, -7.8), (-5, -11), (1, -7), (7, -10.8), (13, -7.6), (18, -12), (24, -9.8), (29.6, -14)]; fx = lambda q, k: (q[0] + fr * 2 * (1 if k % 2 else .5), q[1] - abs(fr) * .8 + .6 * math.sin(tau * p['t'] + k))
    r = f.form(P((-19.6, -24.6), (-23.6, -20), *[fx(q, k) + ((1,) if k % 2 == 0 else ()) for k, q in enumerate(H_)], (24.6, -20), (19.6, -24.6), (9, -22), (0, -21.2), (-9, -22)), FLESH, 4, .16); [f.stroke(P((H_[k][0] * .74, -21.6), ((H_[k][0]) * .9, -16), fx(H_[k], k)), FLESH[1], .7, r) for k in range(1, 10)]; f.stroke(P((-20, -23), (-9, -20.2), (0, -19.4), (9, -20.2), (20, -23)), CAP[3], .8, r)
    # face
    j, no, ey, br, lk = p['jaw'], p['nose'], p['eyes'], p['brow'], p['look']; F_ = lambda *L: P(*[(q[0] + lk, q[1]) + tuple(q[2:]) for q in L])
    for x in (-15.4, 9.4): q = F_((x, -30.6))[0]; b = np.hypot((X - q[0]) / 3.8, (Y - q[1]) / 2.4); f.flat((b < 1) & m & ((b < .7) | CHECK), BLUSH[0]); f.flat((b < .5) & m & CHECK, BLUSH[1])
    for x, w, sg in ((-12, 4.2, -1), (3, 4.8, 1)):
        q = F_((x, -37.6))[0]; f.flat((np.hypot((X - q[0]) / (w + .9), (Y - q[1]) / 4.7) < 1) & m, DARK[1]); f.eye(q[0], q[1] + .3, w, 4., SPORE, ey, -.18 * sg * (1 - br), DARK[0], look=(-1.2, .8), cut=m)
        if ey > .3: f.flat((np.hypot((X - q[0] + 1.3) / 1.3, (Y - q[1] - .8) / (2.2 * min(1, ey))) < 1) & m, DARK[0])
        y = -42 + 3.4 * (1 - min(1, ey)) + 1.2; f.form(F_((x - w - 1.2, -38 + (1 - ey) * 1.4), (x - w * .4, y - 1.4), (x + w * .4, y - 1.4), (x + w + 1.2, -38 + (1 - ey) * 1.4), (x + w * .6, y + 1.6), (x - w * .6, y + 1.6)), FLESH, 2, -.12)                       # tired lids
        f.stroke(F_((x - w * 1.1 * sg, -44 - 1.4 * br - (1.4 if sg * -1 < 0 else 0)), (x, -45.6 + br * .6), (x + w * 1.1 * sg, -43 + 2 * br)), DARK[1], .8, m)
        f.stroke(F_((x + sg * w * .8, -39.6 + (1 - ey) * 3), (x + sg * (w + 2.6), -41 + (1 - ey) * 4)), DARK[0], .6, m)
    if j > .12:
        f.form(F_((-10, -25.6), (-5, -27.4), (1, -25.8), (2 + j, -23 + 2 * j), (-1, -20.6 + 3.4 * j), (-8, -20.6 + 3.4 * j), (-11.6 - j, -23 + 2 * j)), NOSE, 2, -.14); f.flat(ring(F_((-9, -24.8), (-5, -26), (0, -24.8), (.6 + j, -22.8 + 2 * j), (-1.6, -21.4 + 3 * j), (-7.4, -21.4 + 3 * j), (-10 - j, -22.8 + 2 * j))), DARK[0])
        if j > .6: f.form(F_((-7.6, -21.6 + 3 * j), (-4.6, -24 + 2.4 * j), (-1.4, -21.6 + 3 * j)), NOSE, 2, .1, line=DARK[0])
    else: f.stroke(F_((-10, -25), (-5.4, -23.6 - 1.2 * br), (-.6, -25.2)), DARK[0], .9)
    q = F_((-5.2, -31.4))[0]; z = 4.4 + 1.5 * no; f.orb(q[0], q[1], z * 1.12, z, NOSE, .06); f.flat((np.hypot((X - q[0] + z * .42) / 1.5, (Y - q[1] + z * .42) / 1.1) < 1), NOSE[3])                                                             # that nose
    if no > .7: f.flat((np.abs(X - q[0] + 1) < .7) & (Y > q[1] + z - .5) & (Y < q[1] + z + 1.5 + 1.5 * no), FLESH[3])
    # the hat: too wide for any door
    top = [(-47, 7 + 10 * fl), (-43, -5 + 6 * fl), (-29, -19 + 2 * fl), (-14, -32), (-7, -44), (-1, -49), (5, -45), (12, -33), (28, -19 + 2 * fl), (43, -5 + 6 * fl), (48, 8 + 10 * fl)]; brim = [(39, 4 + 7 * fl), (30, 7.4 + 4 * fl), (20, .6 + 2 * fl), (10, 3), (0, -1.6), (-11, 3), (-21, .2 + 2 * fl), (-31, 7 + 4 * fl), (-40, 3 + 7 * fl)]
    m = f.form(V(*[q + ((1,) if k in (0, 10) else ()) for k, q in enumerate(top)], *brim), CAP, 14, -.07, .16, 4)
    f.stroke(V((-47, 7 + 10 * fl), *brim[::-1], (48, 8 + 10 * fl)), CAP[5], 1.1, m, 70); f.stroke(V(*[(x, y - 3) for x, y in [(-45, 5 + 9 * fl)] + brim[::-1] + [(46, 6 + 9 * fl)]]), CAP[1], .6, m, 70)
    for x, y, w in ((-37, -4, 3.4), (-29, -9.6, 4.6), (-19, -6, 5.4), (-6, -9, 5), (6, -6.4, 5.4), (17, -10, 4.4), (27, -6, 5), (37, -4, 3.4), (-23, -17, 4.8), (-11, -18, 4), (1, -17, 5), (12, -20, 4.4), (23, -16.4, 3.8), (-14, -27, 3.6), (-4, -27.6, 4.4), (8, -29, 4), (0, -36.4, 3.6), (-4, -42, 2.6), (3, -43, 2)):          # shaggy, like an old doormat
        yy = y + 3 * fl * (abs(x) / 40) ** 2; f.form(V((x - w, yy - .4), (x - w * .5, yy - 2), (x + w * .4, yy - 2.2), (x + w, yy - .8), (x + w * .7, yy + 1.8, 1), (x + w * .3, yy + .6), (x - w * .1, yy + 2.8, 1), (x - w * .4, yy + .8), (x - w * .8, yy + 2, 1)), CAP, 1.4, -.20 - .10 * (x > 14), line=CAP[2], cut=m)
    if p['top'][1] > .3: q = V((22, -22 + 2 * fl))[0]; kid(q[0], q[1] + 1 - p['top'][0], .62, 7, p['top'][1], -.4, .02, 7)
    if gk < 1: x, y, q, lk = K[0]; kid(CX + x, GROUND - y, 1., 10, q, lk, .04, 1)
    if p['sprout'] > .05:
        for x, k, tl in ((-46, .6, 9), (-24, .5, 7), (53, .62, 10), (18, .46, 7)): z = max(0, min(1.15, p['sprout'] * 1.3 - abs(x) * .004)); (z > .2) and kid(CX + x, GROUND + .2, k, tl, z, 0, .06, int(x) % 9)
    f.p = p; f.nose = F_((-10, -24))[0]; f.hat = (ox, oy); return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tick = {11: .3, 12: .6, 13: .9, 14: 1.15, 15: 1.3, 16: 1.25, 17: .5, 18: .15}.get(i, 0)          # it comes, it comes... no. The children know what it means: they duck
    hop = lambda k: 3 * max(0, math.sin(tau * (2 * t + k))) ** 2 * (tick == 0); sq = lambda k: 1 + .05 * math.sin(tau * (2 * t + k)) - .22 * min(1, tick)
    return figure(sq=1 + .022 * b + .03 * tick, wide=1 - .012 * b, lean=1.5 * l + 6 * tick, cap=(.4 * l2, -.8 * tick, .05 + .025 * l2 + .05 * tick), flap=.16 * l3 - .18 * tick, frill=.4 * l3, nose=.95 * tick, cheek=.5 * tick, eyes={4: .4, 5: .1, 6: .5}.get(i, .8 - .45 * min(1, tick)), brow=.7 * min(1, tick), jaw=.55 * tick if tick > .25 else 0, t=t, kids=((-35, hop(0), sq(0), -.8 * (tick > 0)), (30, hop(.35), sq(.35), -.4), (41, hop(.7), sq(.7), -.8)), top=(hop(.5), sq(.5)))
def ks(a, b, c, d): return ((-35 + a[0], *a[1:]), (30 + b[0], *b[1:]), (41 + c[0], *c[1:])), d
def KD(**k): kids, top = k.pop('all'); return dict(k, kids=kids, top=top)
DK = ks((-3, 0, .75, .6), (2, 0, .75, -.8), (4, 0, .75, -.8), (0, .8))
AT = steps(BASE, None,
    KD(x=2, lean=9, sq=1.02, cap=(0, -1, .07), nose=.6, brow=.5, eyes=.55, jaw=.45, flap=-.15, cheek=.3, t=.1, all=DK),
    KD(x=5, lean=19, sq=1.05, cap=(1, -2, .12), nose=1.1, brow=.9, eyes=.3, jaw=.95, flap=-.35, cheek=.7, frill=.5, t=.2, all=ks((-6, 0, .62, .6), (3, 0, .62, -.8), (6, 0, .62, -.8), (0, .65))),
    KD(x=8, lean=30, sq=1.09, wide=.97, cap=(2, -4, .16), nose=1.5, brow=1.2, eyes=.12, jaw=1.4, flap=-.6, cheek=1.3, frill=1., t=.3, all=ks((-8, 0, .55, .6), (4, 0, .55, -.8), (7, 0, .55, -.8), (0, .55))),
    KD(x=-6, lean=-26, sq=.99, wide=1., cap=(-6, -2, -.16), nose=.8, brow=1.2, eyes=.1, jaw=.5, flap=-.9, cheek=0., frill=-1.4, t=.4, all=ks((-8, 0, .6, .6), (4, 0, .7, -.8), (7, 0, .7, -.8), (7, 1.25))),
    KD(x=-16, lean=-50, sq=.88, wide=1.05, cap=(-13, 4, -.40), nose=.4, eyes=.08, jaw=1.2, flap=.75, frill=-2., t=.5, all=ks((-22, 9, 1.15, .6), (6, 6, 1.2, -.8), (12, 9, 1.2, -.8), (16, 1.3))),
    KD(x=-15, lean=-44, sq=.91, cap=(-11, 3, -.34), jaw=.8, flap=.3, frill=1., t=.6, all=ks((-28, 4, 1.1, .6), (8, 3, 1.1, -.8), (15, 5, 1.1, -.8), (9, 1.15))),
    KD(x=-10, lean=-19, sq=.97, wide=1.02, cap=(-5, 1, -.10), nose=.6, eyes=.35, jaw=.2, brow=.2, flap=-.3, frill=.8, t=.7, all=ks((-24, 0, .7, .6), (7, 0, .7, -.8), (14, 0, .7, -.8), (0, .65))),
    KD(x=-5, lean=-3, sq=1.02, wide=.99, cap=(-1, 0, .08), nose=.7, eyes=.55, jaw=0., flap=.35, frill=-.6, t=.8, all=ks((-13, 4, 1.05, .2), (4, 3, 1.05, -.8), (8, 4, 1.05, -.8), (4, 1.1))),
    KD(x=-1, lean=2, sq=1., wide=1., cap=(0, 0, .04), nose=.3, eyes=.7, brow=0., flap=-.10, frill=.3, t=.9, all=ks((-4, 0, .9, 0), (1, 0, .9, -.6), (3, 0, .9, -.8), (0, .9))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: f.glow(jet(f.nose[0] - 2, f.nose[1] + 2, math.pi - .25, 30, 8, .1) * (~f.solid), SPORE)
    if 5 <= i <= 8:                                                # and the whole litter of the wood comes out
        k = i - 5; x, y = CX - 64, GROUND - 22
        if k < 2: f.glow(jet(x, y, math.pi - .04, (66, 72)[k], (25, 28)[k], .3 + .2 * k, (0, .45)[k], (1.1, .8)[k], .5) * (~f.solid) * (Y < GROUND), SPORE)
        if k == 0: f.glow(blast(CX - 112, GROUND - 28, 17, 1., 4), SPORE)
        f.smoke([(CX - 100 + 9 * n - 3 * k, GROUND - 14 - 24 * abs(math.sin(n * 1.9 + .4)) - 5 * k, (8 + 2.6 * (n % 3)) * (.9, 1.1, .85, .45)[k], .95) for n in range(-3, 4)], FOGS, seed=3); sparks(f, [(CX - 96 + 34 * math.cos(n * 2.1 + k * .3), GROUND - 30 - 6 * k + 25 * math.sin(n * 1.7 + k * .2), 1.2 if (n + i) % 2 else .8) for n in range(14)], SPORE)
    return f
def rk(h, q): return ks((0, h, q, .6), (0, h * .6, q, -.4), (0, h * .8, q, -.6), (h * .7, q))
CT = steps(BASE, None,
    KD(lean=3, cap=(0, 0, .10), eyes=.95, brow=-.4, flap=-.1, t=.1, all=rk(0, 1.)),
    KD(lean=5, sq=1.01, cap=(0, -1, .14), eyes=1.05, brow=-.8, flap=-.2, t=.2, all=rk(2, 1.05)),
    KD(lean=3, sq=.97, wide=1.02, cap=(0, 0, .08), eyes=.5, brow=-.6, flap=.2, t=.3, all=rk(0, .9)),
    KD(lean=0, sq=1.03, wide=1.03, cap=(0, -1, .04), open=1.05, eyes=.12, brow=-.8, flap=-.25, frill=.4, t=.4, sprout=.35, all=rk(5, 1.12)),
    KD(lean=2, sq=1.06, wide=1.05, cap=(0, -1, .07), open=1.08, flap=-.1, frill=-.3, t=.5, sprout=.7, all=rk(1, .95)),
    KD(lean=-1, sq=1.05, wide=1.06, cap=(0, -1, .02), open=1.09, flap=-.25, frill=.4, t=.6, sprout=1.0, all=rk(6, 1.12)),
    KD(lean=2, sq=1.06, wide=1.05, cap=(0, -1, .07), open=1.08, flap=-.1, frill=-.3, t=.7, sprout=.92, all=rk(1, .95)),
    KD(lean=0, sq=1.04, wide=1.03, cap=(0, 0, .04), open=1.05, eyes=.5, brow=-.4, flap=-.2, t=.8, sprout=.95, all=rk(4, 1.08)),
    KD(sq=1.02, wide=1.02, cap=(0, 0, .05), open=1.02, eyes=.7, flap=.1, frill=.2, t=.9, sprout=.55, all=rk(0, .95)),
    KD(sq=1.0, wide=1., open=1., eyes=.8, brow=0., flap=0., frill=0., t=0., sprout=.25, all=rk(1, 1.)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 2 <= i <= 9:                                                # her own cloud: it only rains on her
        k = (.55, .9, 1.05, 1.1, 1.1, 1.05, .85, .5)[i - 2]; f.smoke([(CX - 34 + 11.5 * n + 1.5 * math.sin(i + n), GROUND - 124 - 4.5 * (n % 2) - 2.5 * (n in (3, 4)), (7.4 + 1.6 * (n % 3)) * k * (.7 if n in (0, 6) else 1), .95) for n in range(7)], CLOUD, seed=5)
    if 3 <= i <= 8:
        hot = np.zeros((H, W))
        for n in range(26):
            x = CX - 46 + (n * 37 % 93); y = GROUND - 116 + ((n * 53 + i * 31) % 112); hot = np.maximum(hot, np.where((np.abs(X - .5 - int(x)) < .5) & (Y > y) & (Y < y + 6), .3 + .5 * (Y - y) / 6, 0))
        f.glow(hot * (~f.solid) * (~f.air) * (Y < GROUND), RAIN); top = [(x, np.argmax(f.solid[:, x])) for x in range(int(CX) - 42, int(CX) + 44, 7) if f.solid[:, x].any()]; sparks(f, [(x + (i * 3) % 5, y - 2 - 2 * ((x + i) % 2), 1.2 if (x + i) % 3 else .7) for x, y in top], RAIN)
    return f
HT = steps(BASE,
    KD(x=6, lean=22, sq=.95, wide=1.04, cap=(3, -2, .10), flap=-.7, eyes=.12, brow=-1., nose=.6, jaw=1.1, cheek=.4, frill=1.4, t=.1, all=ks((-4, 9, 1.2, .8), (4, 7, 1.2, .6), (8, 10, 1.2, .6), (10, 1.3))),
    KD(x=11, lean=30, sq=.92, wide=1.06, cap=(5, -3, .16), flap=-1., jaw=1.3, frill=2., t=.2, all=ks((-8, 12, 1.15, .8), (8, 10, 1.15, .6), (14, 13, 1.15, .6), (17, 1.25))),
    KD(x=10, lean=8, sq=.95, wide=1.05, cap=(1, 0, .02), flap=.7, eyes=.4, nose=1., jaw=.7, frill=-.8, t=.35, all=ks((-9, 3, .9, .8), (9, 3, .9, .6), (15, 4, .9, .6), (5, 1.1))),
    KD(x=7, lean=-3, sq=1.02, wide=.99, cap=(-1, 0, .05), flap=-.2, eyes=.5, brow=.8, nose=1.2, jaw=.5, cheek=.5, frill=.5, t=.5, all=ks((-8, 0, .7, .8), (8, 0, .7, .6), (13, 0, .7, .6), (0, .7))),          # and of course, it makes her want to
    KD(x=4, lean=2, sq=1.01, cap=(0, 0, .06), flap=.12, eyes=.65, brow=.4, nose=.6, jaw=0., cheek=0., frill=-.2, t=.65, all=ks((-5, 0, .85, .4), (5, 0, .85, 0.), (8, 0, .85, 0.), (0, .85))),
    KD(x=1, lean=0, sq=1., cap=(0, 0, .05), flap=-.04, eyes=.75, brow=.1, nose=.2, frill=0., t=.8, all=ks((-2, 1, 1., 0.), (2, 1, 1., 0.), (3, 1, 1., 0.), (0, 1.))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
SAD = lambda d, q: ks((-6 - d, 0, q, 1.), (6 + d, 0, q, -1.6), (10 + d, 0, q, -1.6), (0, .8))
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    KD(x=9, lean=6, sq=1.01, wide=1.0, cap=(1, 0, .04), flap=.5, eyes=.95, brow=-1., nose=1., jaw=.6, cheek=.3, frill=-.6, t=.35, all=SAD(2, .9)),
    KD(x=8, lean=16, sq=1.05, wide=.98, cap=(1, -2, .08), flap=-.4, eyes=.3, brow=.4, nose=1.6, jaw=1.2, cheek=1., frill=.4, t=.5, all=SAD(4, .6)),
    KD(x=7, lean=8, sq=.94, wide=1.03, cap=(0, 0, .04), flap=.2, eyes=.6, brow=-1., nose=.8, jaw=.4, cheek=0., t=.6, all=SAD(4, .8)),
    KD(x=7, lean=2, sq=.76, wide=1.08, cap=(0, 0, .02), flap=.45, eyes=.45, nose=.5, jaw=.2, frill=.6, t=.7, all=SAD(5, 1.)),
    KD(x=7, lean=-4, sq=.56, wide=1.13, cap=(0, 1, -.02), flap=.7, eyes=.3, nose=.3, jaw=0., t=.8, all=SAD(6, 1.)),
    KD(x=7, lean=-6, sq=.38, wide=1.17, cap=(0, 1, .02), flap=.85, eyes=.15, nose=0., frill=.3, t=.85, all=SAD(7, 1.05)),
    KD(sq=.26, wide=1.19, cap=(0, -1, .05), flap=.95, eyes=.05, frill=0., t=.9, all=SAD(8, .95)), KD(sq=.22, cap=(0, -1, .05), flap=1., eyes=0., all=SAD(8, .85)), KD(sq=.21, all=SAD(8, .8)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 5 <= i <= 10: k = i - 5; f.smoke([(CX + 7 + (n - 3) * 15 + 3 * math.sin(k + n), GROUND - 12 - 7 * k - 8 * (n % 2), (6.5 + .8 * k) * (1 if k < 3 else 1 - .28 * (k - 2)), .95) for n in range(7)], FOGS, seed=3); sparks(f, [(CX + 7 + 50 * math.cos(n * 1.9), GROUND - 16 - 8 * k - 18 * abs(math.sin(n * 2.3)), 1.1 if (n + i) % 2 else .7) for n in range(9)], SPORE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mycelid', SPORE, CAP
