"""Ojo de Cerradura: somebody looked through it once too often, and now it looks back. It walks on the keys that never opened it."""
import kit; CANVAS = (292, 156, 180, 136); kit.canvas(*CANVAS)
from kit import *
BRASS = ramp('24120e', '6a3e14', 'b07820', 'e6b43c', 'ffe588', 'fffce4'); IRON = ramp('0e101c', '2c3248', '56607c', '909cb2', 'd2dae2'); COVER = ramp('2a0e16', '6c2a22', 'b4523a', 'ea946a'); WHITE = ramp('644258', 'bc9ca6', 'ecdedc', 'fffefa'); IRIS = ramp('06241c', '0e6440', '2eb466', 'a4ee84'); FLESH = ramp('3c0a1e', '8e2240', 'd25064', 'ffa494'); PIT = ramp('06040c', '160c1c'); GAZE = ramp('0a3a20', '1c9a4c', '6cf07c', 'd8ffc0', 'ffffff')
PALETTE = BRASS + IRON + COVER + WHITE + IRIS + FLESH + PIT
#  a1, a2: how far each key-leg opens (radians; they are iron: they do not bend); up: how high it jumps; r: lean of the plate; cv: how much it bows; eye: where the eyeball is, from the middle of the hole, and its radius; look: where the pupil goes; lid: how low its upper lid is; pup: size of the pupil; vein: how bloodshot; cov: the cover that turns on its pin (0 shut); kr: the ring of keys; tear
BASE = dict(x=0., up=0., r=0., cv=0., sq=1., wide=1., a1=.10, a2=-.16, eye=(0., 0., 17.), look=(-6., 1.), lid=.24, pup=1., vein=.4, cov=2.05, kr=0., tear=0., slant=.25)
LEG = 25.
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ht = max(7., LEG * max(math.cos(p['a1']), math.cos(p['a2']))); ox, oy = CX + p['x'], GROUND - ht - p['up']; c, s = math.cos(p['r']), math.sin(p['r'])
    def T(q): v = q[1] * p['sq']; h = -v / 72; u = q[0] * p['wide'] + p['cv'] * h * abs(h); return (ox + u * c - v * s, oy + u * s + v * c) + tuple(q[2:])
    P = lambda *L: [T(q) for q in L]
    def key(hx_, a, lo, k=1.):                                     # a leg: bow at the hip, collars, and the bit for a foot
        o = T((hx_, -3 if k == 1 else 0)); cs, sn = math.cos(a), math.sin(a); L = LEG + 3; K = lambda al, ac: (o[0] - al * sn + ac * cs, min(GROUND + .6, o[1] + al * cs + ac * sn)); f.limb([K(0, 0), K(L * .5, 0), K(L - 1, 0)], (2.7, 2.3, 2.5), IRON, lo, n=26)
        f.form([K(L - 12, -1), K(L - 12, -9.6), K(L - 8.6, -9.6, ) + (1,), K(L - 8.6, -6.4), K(L - 6, -6.4), K(L - 6, -11.6) + (1,), K(L - 1, -11.6) + (1,), K(L, -4), K(L, 2.4), K(L - 3, 3)], IRON, 3, lo + .06); f.flat((np.abs((X - K(L - 4, -7)[0])) < 1.2) & (np.abs(Y - K(L - 4, -7)[1]) < 1.), IRON[0])
        for z in (7, 10.4): f.limb([K(z, -3.2), K(z, 3.2)], (1.3, 1.3), BRASS, .1 + lo, n=8)
    key(11, p['a2'], -.14); key(-9, p['a1'], .05)
    # the lock itself, behind its plate: iron, with the bolt that never went back in
    f.form(P((-15, -8), (-20, -16), (-16, -30), (-20, -44), (-12, -60), (8, -64), (24, -62), (33, -48), (34, -38), (27, -24), (30, -12), (20, -4)), IRON, 5, -.12, .12)
    for q in P((30.4, -46), (24.6, -20)): f.orb(q[0], q[1], 1.5, 1.5, IRON, .2)
    # ring of keys
    e = T((27, -15)); z = p['kr']; m = tube([(e[0] + 5.4 * math.sin(k) + 5 * math.sin(z), e[1] + 5 - 5.4 * math.cos(k)) for k in np.linspace(0, tau, 14)], (1.05, 1.05), 50); b = (e[0] + 5 * math.sin(z), e[1] + 10)
    for n, (g, L, r) in enumerate(((.42, 15, IRON), (-.30, 13, COVER), (.05, 17, BRASS))):
        a = g + z * (1.1 + .2 * n); d = lambda al, ac: (b[0] + al * math.sin(a) + ac * math.cos(a), min(GROUND, b[1] + al * math.cos(a) - ac * math.sin(a))); f.orb(*d(2.4, 0), 2.7, 2.7, r, .1); f.flat(np.hypot(X - d(2.4, 0)[0], Y - d(2.4, 0)[1]) < .9, PIT[0]); f.limb([d(4.6, 0), d(L, 0)], (1.05, 1.05), r, .12, n=12); f.slab([d(L - 4, .6), d(L - 4, 4.2), d(L, 4.2), d(L, .6)], r, .7)
    f.part(m[0], BRASS, m[1] + .1)
    # the plate: brass, cut like the hole it keeps
    m = f.form(P((0, 8, 1), (-5, 1.6), (-13, 1), (-21, -4), (-22.6, -11), (-17, -17), (-15.4, -22), (-23, -29), (-28.4, -40), (-26, -52), (-18, -60.6), (-10, -63), (-9.4, -67), (-12.6, -71, 1), (-5, -69.6), (0, -77, 1), (5, -69.6), (12.6, -71, 1), (9.4, -67), (10, -63), (18, -60.6), (26, -52), (28.4, -40), (23, -29), (15.4, -22), (17, -17), (22.6, -11), (21, -4), (13, 1), (5, 1.6)), BRASS, 7, .03, .10)
    f.stroke(P((-17.6, -4), (-19.4, -10.6), (-14.4, -16.6), (-12.8, -22.6), (-20, -30)), BRASS[1], .7, m); f.stroke(P((17.6, -4), (19.4, -10.6), (14.4, -16.6), (12.8, -22.6), (20, -30)), BRASS[1], .7, m)
    for sx in (-1, 1):                                               # engraved leaves and its four screws
        f.stroke(P((sx * 13, -6), (sx * 16, -9), (sx * 14, -12.6)), BRASS[4 if sx < 0 else 3], .7, m); f.stroke(P((sx * 5, -65), (sx * 9, -66), (sx * 10, -69)), BRASS[1], .6, m)
        for v, w in ((-4.6, 14.4), (-55.4, 19.6)): q = T((sx * w, v)); f.orb(q[0], q[1], 2.1, 2.1, COVER, .1); f.stroke([(q[0] - 1.2, q[1] - 1), (q[0] + 1.2, q[1] + 1)], COVER[0], .45)
    # the hole
    cy = -41.; hole = ring(P((-18.6, cy), (-15.6, cy - 11.4), (-6, cy - 18.2), (6, cy - 18.2), (15.6, cy - 11.4), (18.6, cy), (14.4, cy + 12), (8, cy + 17.4), (11.4, -4, 1), (-11.4, -4, 1), (-8, cy + 17.4), (-14.4, cy + 12))); f.flat(grow(grow(hole)) & m, BRASS[1]); f.flat(grow(hole) & m, BRASS[0]); f.flat(hole, PIT[0]); q = T((1, -14)); f.flat(hole & (np.hypot((X - q[0]) / 7, (Y - q[1]) / 9) < 1), PIT[1])
    rim = grow(grow(hole)) & ~grow(hole) & m; f.flat(rim & (Y > T((0, cy))[1] + 6), BRASS[4])
    # threads of flesh in the slot, and what holds the eye
    ex, ey, er = p['eye']; hc = T((0, cy)); far = math.hypot(ex, ey) > 7; E = (hc[0] + ex, hc[1] + ey)
    for a, b_, w in ((-4, -6.6, 1.3), (1, -2, 1.7), (5, -8, 1.2)): f.limb(P((a * .4, -32), (a, -21), (a * .9, b_ - 3)), (w, w * .9, .8), FLESH, -.04, n=20); q = T((a * .9, b_ - 2.4)); f.orb(q[0], q[1], w * 1.05, w * 1.2, FLESH, .1)
    if far:
        k = math.hypot(ex, ey); sag = 5 + .06 * k; S = [hc, (hc[0] + ex * .3, hc[1] + ey * .3 - sag * .3), (hc[0] + ex * .65, hc[1] + ey * .65 + sag * .5), (E[0] + er * .5 * (1 if ex < 0 else -1), E[1] + 1)]; m2, a_, d_ = f.limb(S, (6.4, 4.6, 4.2, 6.), FLESH, .02, lambda a, d: .16 * np.sin(a * 40 + d * 2), n=70); f.stroke([(x, y - 2) for x, y in S], WHITE[1], .6, m2, 60); f.stroke([(x, y + 2.4) for x, y in S], FLESH[1], .7, m2, 60)
        for g in range(6): a = g * tau / 6 + .3; q = (hc[0] + 13 * math.cos(a), hc[1] + 13 * math.sin(a)); f.limb([(hc[0] + 17 * math.cos(a), hc[1] + 17 * math.sin(a)), q, (hc[0] + 5 * math.cos(a + .3), hc[1] + 5 * math.sin(a + .3))], (2.2, 1.4, .8), FLESH, -.1, n=12)
    # the eye
    ball_ = f.orb(E[0], E[1], er, er, WHITE, .10, line=FLESH[0])[0]; k = er / 17
    for a, L in ((.5, .5), (1.25, .42), (2.0, .55), (2.75, .4), (-.35, .5), (3.6, .42), (5.4, .45)):
        if p['vein'] > .3 or a in (.5, 2.0, -.35): g = L * (.6 + .55 * p['vein']); f.stroke([(E[0] + er * math.cos(a), E[1] + er * math.sin(a)), (E[0] + er * (1 - g * .5) * math.cos(a + .10), E[1] + er * (1 - g * .5) * math.sin(a + .10)), (E[0] + er * (1 - g) * math.cos(a - .06), E[1] + er * (1 - g) * math.sin(a - .06))], FLESH[2], .55 + .15 * p['vein'], ball_, 26)
    lx, ly = p['look']; I = (E[0] + lx * k, E[1] + ly * k); ir = 9.2 * k; fx = 1 - .02 * abs(lx); d = np.hypot((X - I[0]) / fx, Y - I[1]); an = np.arctan2(Y - I[1], X - I[0]); im = (d < ir) & ball_; f.flat((d < ir + 1.1) & ball_, IRIS[0]); f.ink(im, IRIS, .34 + .42 * np.clip(d / ir, 0, 1) + .20 * np.sin(an * 11) * (d > ir * .45) + .16 * (Y > I[1]), .4); pr = 3.7 * k * p['pup']
    pu = (np.hypot(X - I[0], Y - I[1] + pr * .45) < pr) | ((Y > I[1] - pr * .3) & (Y < I[1] + pr * 1.9) & (np.abs(X - I[0]) < pr * (.34 + .26 * (Y - I[1]) / pr))); f.flat(pu & im, PIT[0])
    f.glow(np.where((np.hypot(X - I[0] + ir * .45, Y - I[1] + ir * .5) < 1.9 * k) & ball_, 1., 0) + np.where((np.hypot(X - I[0] - ir * .5, Y - I[1] - ir * .45) < 1. * k) & ball_, .8, 0), GAZE)
    ld = p['lid']
    if ld > .02:
        y0 = E[1] - er + 2 * er * ld; e = ball_ & (Y < y0 + p['slant'] * (X - E[0]) + 2.2 * ((X - E[0]) / er) ** 2 * (1 - ld) * 1.); v = ball(E[0], E[1], er * 1.05)[1]; f.ink(e, FLESH, v * .8 + .06, .5); f.flat(e & ~np.roll(e, -1, 0), FLESH[0]); ld > .3 and f.flat(e & (np.abs(Y - (y0 - er * .28 + p['slant'] * (X - E[0]))) < .6), FLESH[1])
    # its cover, on its pin
    pin = (0, cy - 19.6); a = -p['cov']; R = about(pin, a); f.form(P(*[R((u + pin[0], v + pin[1])) + tuple(z) for u, v, *z in ((-3.4, -3.6), (3.4, -3.6), (6, 4), (16.4, 14), (18.6, 24), (12, 36), (7, 42), (0, 47, 1), (-7, 42), (-12, 36), (-18.6, 24), (-16.4, 14), (-6, 4))]), COVER, 6, .06, .1) if p['cov'] < .75 else f.form(P(*[R((u + pin[0], v + pin[1])) + tuple(z) for u, v, *z in ((-3, -3), (3, -3), (5, 4), (10, 13), (11.4, 20), (7, 28), (0, 34, 1), (-7, 28), (-11.4, 20), (-10, 13), (-5, 4))]), COVER, 5, .06, .1); z = 1. if p['cov'] < .75 else .66
    A_ = lambda *L: P(*[R((u * z + pin[0], v * z + pin[1])) for u, v in L]); f.stroke(A_((-11.4, 21), (-6, 26.4), (0, 28), (6, 26.4), (11.4, 21)), BRASS[4], 1.); [f.stroke(A_((u, v), (u * 1.28, v + 5.4)), BRASS[4], .7) for u, v in ((-9, 24), (-3.4, 27.6), (3.4, 27.6), (9, 24))]; f.stroke(A_((-8, 13), (0, 9.6), (8, 13)), COVER[0], .7); q = T(pin); f.orb(q[0], q[1], 3., 3., BRASS, .15); f.flat(np.hypot(X - q[0], Y - q[1]) < .8, BRASS[1])
    if p['tear'] > .05: y = E[1] + er * .8 + 12 * p['tear']; f.glow(np.where(np.hypot((X - E[0] + 7) * 1.5, (Y - y) * (1 - .3 * (Y < y))) < 2.4, .8, 0), GAZE)
    f.p = p; return f
def key_(i, K):                                                     # a value written at some frames, and the way between them
    return float(np.interp(i, [k[0] for k in K], [k[1] for k in K]))
def idle(i):
    t, b, l, l2, l3 = sway(i); lx = key_(i, ((0, -6), (6, -6), (7, -5), (11, -5), (12, 5.5), (15, 5.5), (17, -6), (24, -6))); ly = key_(i, ((0, 1), (6, 1), (7, 6), (11, 6), (12, -3), (15, -3), (17, 1), (24, 1)))      # her face, what she holds in her hand, the door behind, and back to her
    cov = {19: 1.1, 20: .1, 21: .0, 22: 1.3}.get(i, 2.05 + .10 * l2); st = math.sin(tau * 2 * t)
    return figure(x=.8 * l, r=.045 * l, cv=1.2 * l2, sq=1 + .012 * b, a1=.10 + .07 * max(0, st), a2=-.16 - .07 * max(0, -st), eye=(.4 * l, .5 * b, 17 + .35 * b), look=(lx, ly), cov=cov, kr=.22 * l3, lid=.24 + .05 * l2 + (.14 if 7 <= i < 12 else 0), vein=.4)
ZERO = idle(0).p
AT = steps(ZERO, None, dict(a1=.30, a2=-.34, sq=.96, wide=1.03, r=.05, eye=(1, 1, 15.5), lid=.36, slant=.35, kr=-.2, look=(-6, 1)), dict(x=4, a1=.42, a2=-.36, r=.17, cv=3, sq=.93, wide=1.05, eye=(3, 2, 13), lid=.46, slant=.5, cov=2.5, kr=-.5, pup=.8), dict(x=7, a1=.52, a2=-.30, r=.27, cv=5, eye=(4, 2, 11), lid=.50, cov=2.8, kr=-.8, pup=.65, vein=.8),
    dict(x=-8, up=5, a1=.55, a2=-.62, r=-.20, cv=-5, sq=1.04, wide=.97, eye=(-34, -4, 17.5), lid=.10, cov=1.6, kr=.9, pup=.9, look=(-7, 1), slant=.2), dict(x=-15, up=0, a1=.62, a2=-.50, r=-.29, cv=-6, sq=.97, wide=1.03, eye=(-60, 9, 20.5), lid=.0, cov=1.45, kr=1.1, pup=1.25, vein=1., look=(-8, 1)), dict(r=-.25, eye=(-55, 14, 18.5), lid=.16, cov=1.9, kr=.4, pup=1.), dict(x=-10, a1=.34, a2=-.30, r=-.08, cv=0, sq=1., wide=1., eye=(-26, 9, 17), lid=.3, cov=2.3, kr=-.4, vein=.7), dict(x=-4, a1=.16, a2=-.22, r=.05, cv=2, sq=1.02, eye=(0, 0, 18.6), lid=.0, cov=1.8, kr=-.3, look=(-6, 1)), dict(x=-1, a1=.12, a2=-.18, r=.0, cv=0, sq=.99, eye=(0, 0, 16.6), lid=.32, cov=2.1, kr=.15, vein=.5, pup=1., slant=.25))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 12, GROUND - 1, 5, 16, .7, 3)
    if i == 5:
        x, y = CX - 108, GROUND - 48; f.glow(blast(x, y, 21, 1., 4) * ~f.solid, GAZE); [f.glow(tube([(x + 19 * math.cos(a), y + 21 * math.sin(a)), (x + 30 * math.cos(a), y + 33 * math.sin(a))], (1.5, .3), 14)[0] * .9 * ~f.solid, GAZE) for a in (1.8, 2.45, 3.1, 3.75, 4.4)]
    if i == 6: f.glow(blast(CX - 104, GROUND - 46, 15, .42, 5) * ~f.solid, GAZE)
    return f
CT = steps(ZERO, None, dict(cov=1.2, lid=.4, sq=.98), dict(cov=.05, lid=.6, sq=.95, wide=1.04, a1=.24, a2=-.28, kr=-.2), dict(cov=.0, sq=.93, wide=1.05, a1=.30, a2=-.32), dict(cov=2.9, lid=0., sq=1.05, wide=.98, up=3, a1=.12, a2=-.16, eye=(-2, 0, 20.5), look=(-3, 0), pup=.55, vein=.7, kr=.5), dict(cov=2.75, up=0, sq=1.02, wide=1., eye=(-2, 0, 21.5), pup=.42, vein=1., kr=-.3), dict(x=.8, eye=(-2, 0, 21), pup=.5, tear=.2), dict(x=-.8, eye=(-2, 0, 21.8), pup=.40, tear=.55), dict(x=.5, eye=(-2, 0, 21.2), pup=.48, tear=.9), dict(x=0, eye=(-1, 0, 19), lid=.3, cov=2.2, pup=.8, tear=0., look=(-5, 1)), dict(eye=(0, 0, 17), lid=.55, cov=1.4, pup=1., vein=.6, sq=.98, look=(-6, 1)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); free = ~grow(grow(f.solid))
    if 4 <= i <= 8:                                                # the stare: it opens towards her like the rings of a pond
        k = i - 4; q = (CX - 2, GROUND - 66)
        for n in range(3): R = 32 + 15 * n + 5 * k; d = np.hypot(X - q[0], (Y - q[1]) * 1.12); a = np.abs((np.arctan2(Y - q[1], X - q[0]) % tau) - math.pi); f.glow(np.where((np.abs(d - R) < 1.5 - .3 * n) & (a < .80 - .10 * n) & free, (.95 - .22 * n) * (1 - .08 * k), 0), GAZE)
    return f
HT = steps(ZERO, dict(x=6, r=.26, cv=5, up=2, a1=.62, a2=-.10, eye=(2, 1, 15), lid=.86, slant=-.1, cov=2.7, kr=-1.1, vein=1., look=(3, 2)), dict(x=12, r=.38, cv=7, up=3, a1=.85, a2=-.16, lid=.92, cov=3., kr=-1.4), dict(x=11, up=0, r=.12, cv=1, sq=.96, wide=1.03, a1=.40, a2=-.34, eye=(0, 1, 16), lid=.55, cov=1.5, kr=.8, look=(-4, 4)), dict(x=8, r=-.07, cv=-2, a1=.26, a2=-.24, sq=1., wide=1., lid=.42, slant=.5, cov=2.3, kr=-.5, eye=(0, 0, 17), look=(-6, 1)), dict(x=4, r=.02, cv=0, a1=.16, a2=-.20, lid=.36, slant=.45, cov=1.95, kr=.3, vein=.7), dict(x=1, r=0., lid=.28, slant=.3, cov=2.08, kr=-.1, vein=.5), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(x=10, up=0, r=.06, cv=0, a1=.36, a2=-.30, eye=(-5, 3, 18), lid=.0, cov=2.2, kr=.7, pup=.5, look=(-2, 0)), dict(r=-.10, cv=-2, a1=.40, a2=-.42, eye=(-20, 12, 17.5), lid=.1, look=(3, 4), pup=.7, kr=-.6), dict(r=.10, cv=2, a1=.66, a2=-.62, eye=(-25, 27, 17), lid=.2, look=(5, 5), kr=.6, cov=1.8), dict(r=-.05, cv=0, a1=.98, a2=-.92, eye=(-35, 34, 17), lid=.25, look=(6, 0), kr=-.4, cov=1.5), dict(a1=1.30, a2=-1.26, r=.04, sq=.95, wide=1.04, eye=(-46, 32, 17), lid=.35, look=(2, -6), cov=1.9, kr=.5), dict(a1=1.44, a2=-1.42, r=.16, sq=.98, wide=1.01, eye=(-55, 30, 16.6), lid=.45, look=(-5, -4), cov=1.2, kr=.3), dict(r=.21, eye=(-59, 29.6, 16.4), lid=.6, look=(-6, 2), cov=.45, kr=.1), dict(r=.22, eye=(-60, 29.4, 16.2), lid=.78, look=(-6, 3), cov=.0), dict(lid=.95))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): dust(f, CX + 10, GROUND - 1, 8, 36, 1. if i == 6 else .6, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'eye', GAZE, BRASS
