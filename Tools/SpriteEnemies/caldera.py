"""Calderita: a small copper boiler that holds its breath. Its eyes are its two pressure gauges, and both say the same: too much."""
import kit; CANVAS = (296, 176, 186, 156); kit.canvas(*CANVAS)
from kit import *
COPPER = ramp('2a0c16', '6a2426', 'a8482e', 'dc7c4a', 'f8b684', 'ffe8cc'); VERDI = ramp('123c3c', '2c7468', '66b494', 'b4e4c0'); BRASS = ramp('34180e', '7c4a18', 'c48c2c', 'f0ca62', 'fff6c4'); IRON = ramp('0c0a16', '262436', '4a485c', '7e7c90', 'bcbccc'); DIAL = ramp('8c8478', 'd8cfb6', 'f8f2dc', 'ffffff'); RED = ramp('7a1420', 'd83428', 'ff7a50'); PIT = ramp('08050c', '1a0c14'); STEAM = ramp('54607c', '8e9eb8', 'c8d6e2', 'f4fafc'); HOT = ramp('6a1410', 'd8421a', 'ff9a34', 'ffdc7c', 'fffbe4')
PALETTE = COPPER + VERDI + BRASS + IRON + DIAL + RED + PIT + STEAM
#  puff: how much it is holding in; press: where the needles are (0..1); cheek: how much each cheek swells; heat: how red it goes; nz: how long the nozzle is; ang: where it points; valve: how far the valve jumps; arm: the two pipes (how high the elbow goes); b1, b2: near and far foot; dents: how crumpled; wisp: what escapes from its lips
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., puff=1., press=.62, cheek=1., heat=.30, nz=8., ang=.05, valve=0., lost=None, arm=(0., 0.), b1=(-11., 0., 0.), b2=(12., 0., 0.), eyes=.92, brow=.5, look=(-1.4, .4), dents=0., vt=0., fire=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=62); pf = p['puff']; B = lambda q: at((q[0] * (1 + (pf - 1) * 1.15), -9 + (q[1] + 9) * (1 + (pf - 1) * .8)) + tuple(q[2:])); P = lambda *L: [B(q) for q in L]; dn = p['dents']; bx = X - CX - p['x']
    green = noise(bx * .16 + 3, (Y - GROUND) * .07, 8) + .3 * noise(bx * .6, (Y - GROUND) * .5, 9)
    def copper(m, R, lo=0., much=.86): v = relief(m, R) + lo + .12 * (noise(bx * .34, (Y - GROUND) * .34, 3) - .5); f.part(m, COPPER, v); f.ink(m & (green > much), VERDI, v + .02); return m
    # feet: two bends of pipe, with their flanges
    def foot(d, x0, lo):
        q = B((x0, -14)); a = (CX + d[0], min(GROUND, GROUND + d[1]) - 4); c, s = math.cos(d[2]), math.sin(d[2]); F = lambda *L: [(a[0] + u * c - v * s, a[1] + u * s + v * c) + tuple(e) for u, v, *e in L]
        f.limb([q, ((q[0] + a[0]) / 2 + (2 if x0 > 0 else -2), (q[1] + a[1]) / 2), F((1, -2))[0]], (4.2, 4., 3.8), COPPER, lo, n=20); f.form(F((-9, 4, 1), (-8.4, .4), (-4, -2.4), (4, -2.6), (6.4, 1), (6.4, 4, 1)), IRON, 3, .10 + lo); f.stroke(F((-6.6, .2), (-2.6, -1.6)), IRON[4], .6)
    foot(p['b2'], 11, -.16); foot(p['b1'], -10, .02)
    # arms: two pipes that go out of its shoulder and come back to its hip, as whoever is losing patience
    for s, e, lo in ((1, p['arm'][1], -.10), (-1, p['arm'][0], .06)):
        L = P((s * 22, -45), (s * 34, -45 - 7 * e), (s * 40, -35 - 9 * e), (s * 33, -23 - 4 * e), (s * 22, -21)); copper(tube(L, (3.1, 3.3, 3.4, 3.2, 3.), 60)[0], 4, lo, 1.02)
        for q in (L[0], L[4]): f.orb(q[0], q[1], 3., 4.8, BRASS, lo, s * .2)
        q = curve(L, .5); f.orb(q[0], q[1], 4.6, 4.2, BRASS, lo + .06); f.flat(np.hypot(X - q[0], Y - q[1]) < 1, BRASS[0])
    # the valve on the crown, with its weight, that dances on the steam
    v = p['valve']; q0 = q = B((3, -57)); z = p['vt']; f.slab(P((-3, -54), (-2.4, -62), (8.4, -62), (9, -54)), BRASS, .56, .5); f.form([(q[0] - 7.6, q[1] - 4), (q[0] - 6.4, q[1] - 7.4), (q[0] + 6.4, q[1] - 7.4), (q[0] + 7.6, q[1] - 4), (q[0], q[1] - 3)], BRASS, 2, .08)
    c, s = math.cos(z), math.sin(z); V = lambda *L: [(q[0] + u * c - w * s, q[1] - 7 - 5 * v + u * s + w * c) + tuple(e) for u, w, *e in L]
    if p['lost']: lo_ = p['lost']; c, s = math.cos(lo_[2]), math.sin(lo_[2]); V = lambda *L: [(CX + lo_[0] + u * c - (w + 6) * s, GROUND + lo_[1] + u * s + (w + 6) * c) + tuple(e) for u, w, *e in L]
    elif v > .15: f.limb([(q[0], q[1] - 6), V((0, 0))[0]], (1.4, 1.4), IRON, .1, n=8)
    f.form(V((-5.6, 0, 1), (-5.6, -3.4, 1), (-3.4, -5), (-2.6, -8), (2.6, -8), (3.4, -5), (5.6, -3.4, 1), (5.6, 0, 1)), BRASS, 3, .02); f.form(V((-4, -8), (-4.6, -12), (0, -14.4), (4.6, -12), (4, -8)), RED, 3, .16); f.stroke(V((-2.6, -11.4), (-.6, -12.8)), DIAL[2], .6)
    # the body, blown like an onion
    m = ring(P((-15, -10), (-24, -17), (-29, -29), (-27, -42), (-18, -52.6), (-8, -57), (9, -57), (19, -52.6), (27, -42), (29, -29), (24, -17), (15, -10))); copper(m, 13, .02); body = m
    for s in (-1, 1): f.stroke(P((s * 9.5, -56), (s * 22, -44), (s * 25, -29), (s * 20.4, -17)), COPPER[1], .7, m); [f.flat(np.hypot(X - w[0], Y - w[1]) < .95, COPPER[4 if s < 0 else 3]) for w in (tuple(curve(P((s * 11.6, -56), (s * 24.4, -44), (s * 27.2, -29), (s * 22.4, -17)), k)) for k in (.16, .32, .48, .64, .8))]
    f.stroke(P((-21, -44), (-23.6, -34), (-22.6, -27)), COPPER[5], 1., m)
    # iron waist, with the mouths of its fire
    w = ring(P((-25.6, -20, 1), (-22.6, -12), (-14, -8), (0, -6.6), (14, -8), (22.6, -12), (25.6, -20, 1), (13, -15.6), (0, -14.6), (-13, -15.6))); f.part(w, IRON, relief(w, 5) + .02)
    for x in (-16, -8, 0, 8, 16): g = 1.4 * abs(x / 16) ** 2; f.glow(np.where(poly(P((x - 2.2, -12.4 - g), (x + 2.2, -12.4 - g), (x + 1.6, -9 - g), (x - 1.6, -9 - g))), (.52 + .35 * noise(X * .5, Y * .3 + p['press'] * 9, 6)) * p['fire'], 0), HOT) if p['fire'] > .15 else f.flat(poly(P((x - 2.2, -12.4 - g), (x + 2.2, -12.4 - g), (x + 1.6, -9 - g), (x - 1.6, -9 - g))), PIT[0])
    f.form(P((-19, -52.4), (-9, -57.6), (3, -58.6), (13, -57), (20, -52.4), (13, -53.4), (3, -54.6), (-9, -53.4)), BRASS, 3, .06); [f.flat(np.hypot(X - w[0], Y - w[1]) < .8, BRASS[0]) for w in P((-10, -55), (-3, -56.3), (4, -56.6), (11, -55.4))]
    # it blushes: the cheeks, and then all of it
    h = p['heat']; ck = p['cheek']
    for x, r, lo in ((-19, 8.6, .10), (12, 9.4, .04)):
        q = B((x - (2.4 * (ck - 1) if x < 0 else -1.2 * (ck - 1)), -26)); r *= .72 + .28 * ck; m = np.hypot((X - q[0]) / r, (Y - q[1]) / (r * .92)) < 1; f.orb(q[0], q[1], r, r * .92, COPPER, lo + .04, line=COPPER[1]); d = np.hypot(X - q[0] - 1, Y - q[1] - .5) / r; f.ink(m & (d < .42 + .75 * h), HOT, .16 + .75 * h - .42 * d + .10 * (Y < q[1] - 1), .35); f.stroke([(q[0] - r * .6, q[1] - r * .45), (q[0] - r * .2, q[1] - r * .68)], COPPER[5], .8)
    # the lips: a nozzle of brass, tight shut on what it does not say
    q = B((-3, -26)); a = math.pi + p['ang']; nz = p['nz']; e = (q[0] + math.cos(a) * nz, q[1] + math.sin(a) * nz); f.orb(q[0], q[1], 5.6, 6.6, BRASS, -.16); f.limb([q, ((q[0] + e[0]) / 2, (q[1] + e[1]) / 2), e], (5.2, 4., 4.6), BRASS, -.02, n=20); f.orb(e[0], e[1], 4.8, 6.4, BRASS, .16, a); f.orb(e[0] - 1.4, e[1], 2.7, 3.6, PIT, -.1, a, line=BRASS[1]); f.tip = (e[0] - 2, e[1]); f.ang = a
    # the gauges: a hand of iron for a pupil
    for x, y, r, n in ((-14.6, -40.6, 9., 1), (8, -41.4, 8., -1)):
        q = B((x, y)); lx = q[0] + p['look'][0] * .6; f.orb(q[0], q[1], r + 1.8, r + 1.7, BRASS, .06); d = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], X - q[0]); m = d < r; f.ink(m, DIAL, .86 - .30 * (X > q[0] + r * .45) - .25 * (Y < q[1] - r * .6), .3)
        f.flat(m & (d > r - 3.2) & (an > -1.35) & (an < .40), RED[1]); [f.flat(m & (np.hypot(X - q[0] - (r - 1.8) * math.cos(g), Y - q[1] - (r - 1.8) * math.sin(g)) < .85), PIT[1]) for g in (-3.5, -2.85, -2.2, -1.6)]
        g = -3.6 + 3.9 * p['press'] + (.16 if n < 0 else 0); f.stroke([(q[0] - 2.4 * math.cos(g), q[1] - 2.4 * math.sin(g)), (q[0] + (r - 1.6) * math.cos(g), q[1] + (r - 1.6) * math.sin(g))], RED[0], .85, m); f.flat(np.hypot(X - lx, Y - q[1] - p['look'][1]) < 2.7, PIT[0]); f.flat(np.hypot(X - lx + 1, Y - q[1] - p['look'][1] + 1) < .75, DIAL[3])
        o = p['eyes']; b = p['brow']; lid = (d < r + .6) & (Y - q[1] < -r + 1.6 + 2 * r * (1 - min(1, o)) + n * (X - q[0]) * (.10 + .50 * b)); f.part(lid, COPPER, .50 + .28 * (Y < q[1] - r * .55) - .12 * (n < 0), line=COPPER[0])
        if o < .5: f.stroke([(q[0] - r, q[1] + r * .5), (q[0], q[1] + r * .8), (q[0] + r, q[1] + r * .5)], COPPER[1], .6, lid)
    if dn > .05:                                                      # what remains of a sheet of copper that was a boiler
        for L in ([(-26, -36), (-12, -31), (-3, -35), (14, -30), (25, -36)], [(-24, -22), (-8, -19), (8, -22), (24, -20)], [(-4, -50), (2, -45), (-1, -38)], [(20, -48), (15, -42), (21, -36)]): f.stroke(P(*L), COPPER[0], .8 * min(1, dn * 1.4), body); f.stroke([(x, y + 1.3) for x, y in P(*L)], COPPER[4], .5 * min(1, dn * 1.2), body)
    f.p = p; f.B = B; f.crown = V((0, -2))[0] if not p['lost'] else (q0[0], q0[1] - 6); return f
def steam(f, L, seed=1, over=False): f.smoke([(CX + x, GROUND + y, r, k) for x, y, r, k in L if r > .8], STEAM, over, seed)
def gush(f, reach, wide, t, k=1.):                                   # what comes out all at once: white at the lips, torn at the end
    x, y = f.tip; a = f.ang; L = [(x - CX + math.cos(a) * reach * q + 2.2 * math.sin(n * 2.4 + t * 9), y - GROUND + math.sin(a) * reach * q + wide * .30 * q * math.sin(n * 1.7 + t * 7), 2.6 + wide * q ** .8 * (.52 + .12 * math.sin(n * 3.1 + t * 5)), .98) for n, q in enumerate(np.linspace(.04, 1, 11))]
    steam(f, L, 3 + int(t * 10)); h = jet(x, y, a, reach * .80, wide * .42, t, 0, 1.05, .30); f.glow(h * (X < x + 1) * ~f.solid, STEAMLIT)
STEAMLIT = ramp('8e9eb8', 'c8d6e2', 'f4fafc', 'ffffff')
def pip(f, k, n=1):                                                  # a small puff that gets away from the valve or the lips
    if 0 <= k < 7: x, y = f.crown if n else f.tip; steam(f, [(x - CX + (1.5 * math.sin(k * 1.2) if n else -3 - 2.4 * k), y - GROUND + (-6 - 3.6 * k if n else -1 - 1.6 * k), (1.4 + .55 * k) * (1 if k < 5 else .8 - .3 * (k - 5)), .95)], 5 + n)
def idle(i):
    t, b, l, l2, l3 = sway(i); q = math.sin(tau * 6 * t); hold = .5 - .5 * math.cos(tau * t); go = i in (17, 18, 19)          # it fills, it trembles, and the valve lets go a hiccup
    f = figure(puff=1 + .045 * hold - (.05 if go else 0), press=.52 + .22 * hold + .02 * q - (.12 if go else 0), cheek=1 + .22 * hold - (.25 if go else 0), heat=.28 + .22 * hold, lean=.9 * l + .4 * q * hold, sq=1 + .008 * q * hold + (.03 if i == 17 else -.02 if i == 19 else 0), valve={17: 1.2, 18: .8, 19: .3}.get(i, .10 * max(0, q) * hold), vt={17: .3, 18: -.25, 19: .1}.get(i, .05 * q * hold), arm=(.25 * l2, .25 * l3), eyes={6: .5, 7: .06, 8: .5, 17: 1.05, 18: 1.}.get(i, .92), brow=.5 + .3 * hold - (.6 if go else 0), nz=8 + .8 * hold)
    pip(f, (i - 17) % 24, 1); pip(f, (i - 5) % 12, 0); return f
ZERO = idle(0).p
AT = steps(ZERO, None, dict(puff=1.05, press=.66, cheek=1.25, heat=.42, lean=4, sq=.98, nz=6.5, arm=(.4, .4), eyes=.8), dict(puff=1.12, press=.80, cheek=1.6, heat=.62, lean=9, sq=.95, wide=1.03, x=3, nz=5, arm=(.9, .8), eyes=.6, brow=.9, vt=.1, b2=(16, 0, 0.)), dict(puff=1.22, press=1., cheek=2., heat=.95, lean=13, sq=1., wide=1., x=5, y=0, nz=4, arm=(1.4, 1.2), eyes=.45, brow=1.1, valve=.4, vt=-.15, b1=(-14, -5, .3), b2=(18, 0, 0.)), dict(puff=1.12, press=1., cheek=1.7, heat=.9, lean=-13, sq=.98, x=-24, y=9, nz=11, ang=-.10, arm=(-.6, 1.6), eyes=1., brow=1., valve=.8, vt=.3, b1=(-42, -7, .35), b2=(-6, -5, -.5)), dict(puff=.92, press=.55, cheek=1.1, heat=.7, lean=-15, sq=.92, wide=1.05, x=-36, y=0, nz=15, ang=-.12, arm=(-1.2, .6), eyes=.7, brow=1.2, valve=.2, vt=0., b1=(-52, 0, 0.), b2=(-20, 0, 0.)), dict(puff=.84, press=.30, cheek=.7, heat=.45, lean=-9, sq=.94, x=-32, nz=14, arm=(-.8, -.2), eyes=.8), dict(puff=.80, press=.12, cheek=.45, heat=.25, lean=3, sq=.93, wide=1.02, x=-24, nz=10, ang=.05, arm=(-1., -1.), eyes=.55, brow=-.3, valve=0., b1=(-37, 0, 0.), b2=(-12, -4, 0.)), dict(puff=.88, press=.30, cheek=.7, lean=5, sq=1.02, wide=1., x=-11, y=3, nz=8, arm=(-.3, -.3), eyes=.9, brow=.2, b1=(-24, -5, .1), b2=(3, 0, 0.)), dict(puff=.96, press=.44, cheek=.9, heat=.27, lean=1, sq=.99, x=-2, y=0, arm=(0., .1), b1=(-13, 0, 0.), b2=(11, -3, 0.), brow=.45))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 3: pip(f, 1, 1)
    if i == 4: gush(f, 26, 9, .1)
    if i == 5: gush(f, 84, 27, .3); dust(f, CX - 44, GROUND - 1, 7, 26, .7, 3); sparks(f, [(CX - 134 + (n * 13) % 50, GROUND - 6 - (n * 17) % 46, 1.1) for n in range(6)], HOT)
    if i == 6: x, y = f.tip; gush(f, 34, 9, .5); steam(f, [(-74 - 9 * n, -24 - 9 * (n % 3) - 3 * n, 7.5 - .7 * n, .95) for n in range(6)], 6)
    if i == 7: pip(f, 1, 0); steam(f, [(-78 - 9 * n, -36 - 9 * (n % 3) - 3 * n, 4.6 - .6 * n, .95) for n in range(5)], 7)
    return f
CT = steps(ZERO, None, dict(puff=1.04, press=.7, heat=.4, cheek=1.2, eyes=1., brow=.2, lean=1), dict(puff=1.08, press=.82, heat=.55, lean=-2, cheek=1.4, valve=.3, vt=.15, arm=(.6, .6), brow=-.2), dict(puff=1.13, press=.95, heat=.75, lean=2, sq=.95, cheek=1.6, valve=.5, vt=-.2, eyes=1.1, arm=(.9, .9), brow=-.5), dict(puff=1.10, press=1., heat=.95, sq=1.08, wide=.97, lean=0, valve=2.2, vt=.12, y=3, arm=(1.7, 1.7), brow=-.8, eyes=1.15), dict(puff=1.08, valve=2.6, vt=-.12, sq=1.05, y=5, arm=(1.5, 1.8)), dict(puff=1.06, valve=2.4, vt=.14, y=3, arm=(1.8, 1.5)), dict(puff=1.04, press=.9, valve=2.6, vt=-.14, y=5, heat=.8), dict(puff=1.0, press=.8, valve=2.0, vt=.1, y=2, heat=.65, arm=(1.2, 1.2)), dict(puff=.96, press=.6, valve=.9, vt=-.1, y=0, sq=.95, wide=1.03, heat=.45, arm=(.4, .4), eyes=.9, brow=0., cheek=1.), dict(puff=.98, press=.5, valve=.2, vt=.05, sq=1., wide=1., heat=.3, arm=(0., 0.), brow=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (2, 3): pip(f, i - 1, 1)
    if 4 <= i <= 9:                                                # the kettle: one column that goes up, opens and falls round it like a bell
        k = i - 4; x, y = f.crown[0] - CX, f.crown[1] - GROUND; L = []; g = min(1, .45 + .28 * k) * (1 if k < 4 else .85)
        L += [(x + 1.6 * math.sin(n * 1.3 + i), y - 3 - 6 * n * g, (2.6 + 1. * n) * (1 if k < 4 else .55 if k == 4 else 0), .98) for n in range(5)]
        for s in (-1, 1):
            for n in range(13): u = (n + .5) / 13; q = curve([(x, y - 25 * g), (s * 26, y - 32 * g), (s * 52, -60), (s * 60, -30), (s * 56, -8)], min(1, u * (.45 + .28 * k))); L.append((q[0] + 1.6 * math.sin(n * 2 + i * 1.3), q[1] + 1.6 * math.cos(n * 3 + i), (7. + 1.8 * math.sin(n * 2.3)) * (1 if k < 3 else 1.05 - .28 * (k - 2)), .97))
        steam(f, L, 8 + i)
        if k < 5:
            for n in range(3): d = np.hypot(X - f.crown[0], (Y - f.crown[1] + 6)); an = np.abs((np.arctan2(Y - f.crown[1] + 6, X - f.crown[0]) + math.pi / 2)); f.glow(np.where((np.abs(d - 16 - 8 * n - 3 * (i % 2)) < 1) & (an > .55) & (an < 1.15) & ~f.solid, .9 - .22 * n, 0), HOT)
    return f
HT = steps(ZERO, dict(x=7, lean=12, sq=.97, puff=.95, press=.95, cheek=.8, heat=.6, eyes=.25, brow=-.4, valve=1.6, vt=.5, arm=(1.6, -.6), b1=(-7, -8, .4), b2=(20, 0, 0.), nz=6), dict(x=12, lean=15, press=1., heat=.75, eyes=.2, valve=2.2, vt=.8, arm=(2., -1.), b1=(-3, -13, .6), b2=(24, 0, 0.)), dict(x=11, lean=2, sq=.90, wide=1.06, puff=1.04, press=.9, cheek=1.4, heat=.8, eyes=.8, brow=.8, valve=.6, vt=-.3, arm=(.2, .8), b1=(0, 0, 0.), b2=(24, 0, 0.)), dict(x=7, lean=-4, sq=1.0, wide=1., puff=1.07, heat=.75, brow=1.2, valve=.3, vt=.15, arm=(.7, .5), b1=(-4, 0, 0.), b2=(20, -4, 0.)), dict(x=3, lean=1, puff=1.05, press=.8, heat=.6, cheek=1.3, valve=0., vt=0., arm=(.4, .3), b1=(-8, -3, 0.), b2=(15, 0, 0.), brow=1.), dict(x=1, lean=0, puff=1.02, press=.66, heat=.42, cheek=1.1, b1=(-11, 0, 0.), b2=(12, 0, 0.), brow=.7, eyes=.92, arm=(.1, .1), nz=8), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); pip(f, i, 1); return f
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(x=10, lean=0, sq=1.0, puff=1.16, press=1., cheek=1.9, heat=1., eyes=1.1, brow=-.8, valve=.4, vt=.2, arm=(1.6, 1.6), b1=(-1, 0, 0.), b2=(23, 0, 0.), nz=5), dict(puff=1.24, cheek=2.1, lean=2, sq=1.02, vt=-.3, arm=(2., 2.), eyes=1.2), dict(puff=1.12, press=.8, lean=-6, x=14, y=9, valve=5.5, vt=.7, nz=13, cheek=1.2, arm=(1., 2.4), dents=.3, heat=.8, b1=(-2, -10, .4), b2=(26, -6, -.4)), dict(puff=.98, press=.55, lean=7, x=20, y=4, lost=(52, -88, 1.9), cheek=.8, heat=.55, dents=.5, b1=(6, -2, -.2), b2=(33, -9, .5), arm=(.2, .8)), dict(puff=.84, press=.35, lean=-3, x=22, y=0, sq=.88, wide=1.04, valve=0., lost=(66, -44, 4.4), vt=.2, cheek=.5, heat=.35, dents=.75, eyes=.8, brow=-1., b1=(9, 0, 0.), b2=(34, 0, 0.), arm=(-.6, -.4), nz=11), dict(lost=(74, -7, 7.6), puff=.74, press=.18, sq=.74, wide=1.12, lean=3, cheek=.3, heat=.15, dents=1., eyes=.6, arm=(-1.1, -1.), b1=(5, 0, 0.), b2=(38, 0, 0.), fire=.5), dict(lost=(79, -11, 9.6), puff=.68, press=.06, sq=.60, wide=1.2, lean=1, cheek=.2, heat=0., eyes=.42, arm=(-1.5, -1.4), fire=.25, nz=9), dict(lost=(83, -6.6, 10.95), sq=.57, wide=1.22, press=0., eyes=.25, fire=.1), dict(lost=(84, -6.6, 11.0), eyes=.06, fire=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (2, 3): L = [f.B(q) for q in ((-27, -38), (27, -36), (20, -52), (-20, -18))]; [steam(f, [(x - CX + s * 6 * n, y - GROUND - 1.5 * n, 2.2 + 1.1 * n, .97) for n in range(1, 3 + i - 1)], 4 + s) for (x, y, *_), s in zip(L, (-1, 1, 1, -1))]
    if i in (4, 5): gush(f, 40 - 10 * (i - 4), 10 - 2 * (i - 4), .2 * i); x, y = f.crown[0] - CX, f.B((3, -60))[1] - GROUND; steam(f, [(x - 2 + 1.5 * math.sin(n), y - 5 * n, 2.4 + .7 * n, .97) for n in range(5)], 9)
    if i == 6: dust(f, CX + 22, GROUND - 1, 8, 36, .9, 6); pip(f, 1, 0)
    if 7 <= i <= 12: pip(f, i - 6, 0)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bellows', HOT, COPPER
