"""Estrella Caída: it is dying, and it is bigger every day it dies. Do not be near when it is done."""
import kit; CANVAS = (224, 150, 134, 130); kit.canvas(*CANVAS)
from kit import *
ROCK = ramp('140a1e', '2f1a38', '5a3350', '8f5a62', 'c8906a'); CORE = ramp('5a1a3a', 'c0344a', 'ff8a3a', 'ffe07a', 'ffffff'); CRYS = ramp('1b2468', '3f6fd8', '8ad0ff', 'f0ffff')
PALETTE = ROCK + CRYS
#  five arms. a: how each one leans, sc: its size, open: how far the crust has come apart
BASE = dict(x=0, y=0, r=0., sc=1., open=.35, eye=1., mouth=.2, arms=(0, 0, 0, 0, 0), halo=.4, t=0., bits=(), look=(-1., .3), sq=1.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - 46 - p['y']; r = p['r']; S = p['sc']; g = p['open']; t = p['t']; sq = p['sq']
    d = np.hypot(X - ox, Y - oy); an = np.arctan2(Y - oy, X - ox); h = p['halo']
    if h > 0:
        ray = .5 + .5 * np.sin(an * 11 + tau * t) * np.sin(an * 4 - tau * t * 2); R = (25 + 15 * h * (.55 + .7 * ray)) * S; q = np.clip(1.1 - d / R, 0, 1); f.glow(np.where((d < R) & (CHECK | (q > .34 - .10 * h)), np.minimum(.24 + .13 * h, q * (.42 + .4 * h)) + (BAYER - .5) * .16, 0), CORE)
    tips = []; pts = []
    for k in range(5):
        a = r - math.pi / 2 + k * tau / 5 + p['arms'][k]; L = (39 if k == 0 else 36) * S; b = r - math.pi / 2 + (k + .5) * tau / 5; pts += [(ox + math.cos(a) * L / math.sqrt(sq), oy + math.sin(a) * L * sq) + (1,), (ox + math.cos(b) * 17.5 * S / math.sqrt(sq), oy + math.sin(b) * 17.5 * S * sq)]; tips.append((ox + math.cos(a) * L, oy + math.sin(a) * L, a))
    pts = [(x, min(y, GROUND + 1)) + tuple(z) for x, y, *z in pts]; m = ring(pts); f.part(m, ROCK, relief(m, 11) + .04 + .20 * (noise(X * .22, Y * .22, 9) - .5))
    for k in range(5):                                          # each arm: a ridge, a facet of crystal at its end
        x, y, a = tips[k]; e = (ox + math.cos(a) * 12 * S, oy + math.sin(a) * 12 * S); n = (-math.sin(a), math.cos(a)); sd = 1 if n[0] * LX + n[1] * LY > 0 else -1; fa = poly([e, (x, y), (ox + math.cos(a + sd * .62) * 17 * S, oy + math.sin(a + sd * .62) * 17 * S)]) & m; f.ink(fa, ROCK, relief(m, 11) + .22, .5); f.part(poly([(x + math.cos(a) * 2, y + math.sin(a) * 2), (x - math.cos(a) * 9 + n[0] * 3.4, y - math.sin(a) * 9 + n[1] * 3.4), (x - math.cos(a) * 9 - n[0] * 3.4, y - math.sin(a) * 9 - n[1] * 3.4)]) & (Y < GROUND + 1), CRYS, .55 + .3 * (((X - x) * n[0] + (Y - y) * n[1]) * sd > 0), .3)
    # the cracks, and the light that wants out
    for k in range(5):
        a = r - math.pi / 2 + k * tau / 5 + p['arms'][k]; L = 30 * S; w = .5 + 2.6 * g; z = lambda q, o: (ox + math.cos(a + o) * L * q, oy + math.sin(a + o) * L * q); tm, _, tq, td = tube([z(.28, 0), z(.52, .16), z(.72, -.12), z(.98, .06)], (w * 1.3, w, w * .8, .4), 34); f.glow(np.where(tm & m, (.45 + .6 * g) * (1.15 - tq * .5) * (.8 + .3 * np.sin(tq * 9 - tau * t * 2)), 0), CORE)
        b = a + tau / 10; tm = tube([(ox + math.cos(b) * 8 * S, oy + math.sin(b) * 8 * S), (ox + math.cos(b + .1) * 13 * S, oy + math.sin(b + .1) * 13 * S)], (w * .7, .4), 12)[0]; f.glow(np.where(tm & m, .4 + .5 * g, 0), CORE)
    # a face in the middle of the fire
    fc = d < 12.6 * S; f.part(fc & m, ROCK, .10); f.glow(np.where(d < 11.8 * S, .50 + .32 * g + .16 * (noise(X * .25 + t * 5, Y * .25, 7) - .5) - d * .012, 0), CORE); lx, ly = p['look']; e = p['eye']
    for ex, sl in ((-4.6, .5), (4.2, -.5)):
        zx, zy = ox + (ex + lx) * S, oy + (-1.6 + ly) * S; q = ((X - zx) / (2.6 * S)) ** 2 + ((Y - zy) / (3.2 * S * max(.2, e))) ** 2 < 1; q &= Y - zy > -2.6 * S * e + sl * (X - zx) * (1 if e < 1.2 else .2); f.light[q] = ROCK[0]; f.lit |= q
    mo = p['mouth']; q = ((X - ox - lx * S) / ((3.4 + 1.6 * mo) * S)) ** 2 + ((Y - oy - (5 + ly + mo) * S) / ((.8 + 3.4 * mo) * S)) ** 2 < 1; f.light[q] = ROCK[0]; f.lit |= q
    for x, y, k in p['bits']: a = x * .3; f.orb(CX + x, min(GROUND, GROUND + y), k, k * .85, ROCK, .1); sparks(f, [(CX + x - 2, min(GROUND, GROUND + y) - 1, .9)], CORE)
    f.p = p; return f
def orbit(t, R=1.): return [(math.cos(tau * t + k * tau / 3) * 47 * R, -46 + math.sin(tau * t + k * tau / 3) * 15 * R, 2.6 - .5 * k) for k in range(3)]
def idle(i):
    t, b, l, l2, l3 = sway(i); beat = max(0, math.sin(tau * t * 2)) ** 3
    return figure(t=t, y=2.4 * b, r=.05 * l, sc=1 + .03 * beat, open=.32 + .22 * beat, halo=.36 + .20 * beat, arms=(.04 * l2, .06 * l3, .05 * l2, -.05 * l2, -.06 * l3), bits=orbit(t), eye={16: .4, 17: .15, 18: .5}.get(i, 1.), look=(-1.2 + .8 * l3, .3))
AT = steps(BASE, None, dict(x=4, y=3, r=.25, sc=.97, halo=.5), dict(x=10, y=12, r=.8, sc=.94, open=.6, halo=.8, eye=1.2, mouth=.4), dict(x=11, y=17, r=1.5, sc=.95, open=.8, halo=1.), dict(x=-26, y=-6, r=-.9, sc=1.1, open=1., halo=1.4, mouth=1., eye=1.4, arms=(-.2, -.2, -.2, -.2, -.2)), dict(x=-31, y=-9, r=-1.7, sc=1.04, sq=.92, halo=1.), dict(x=-24, y=4, r=-2.0, sq=1., halo=.7, open=.7, mouth=.5, arms=(0, 0, 0, 0, 0)), dict(x=-13, y=8, r=-1.256 - .25, sc=1., halo=.5, open=.5, eye=1., mouth=.2), dict(x=-4, y=4, r=-1.256 - .06, halo=.4, open=.35), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12, bits=orbit(i / 12) if i not in (4, 5) else [(-70 - k * 7, -24 - (k * 17) % 34 + (i - 4) * 6, 2.4) for k in range(4)])
    if i == 5: g = f; f.glow(blast(CX - 60, GROUND - 26, 28, .9, 4) * ~f.solid, CORE); dust(f, CX - 60, GROUND + 1, 8, 22, .9, 3)
    if i == 4:
        for k in range(4): x0, y0 = CX + 4 + k * 5, GROUND - 58 - k * 8; f.glow(np.where((np.abs((Y - y0) - (X - x0) * -.55) < 1) & (X > x0) & (X < x0 + 30), .7 * (1 - (X - x0) / 30), 0) * ~f.solid, CORE)
    return f
CT = steps(BASE, None, dict(sc=.95, open=.2, halo=.2, eye=.5), dict(sc=.88, open=.1, halo=.1, eye=.25, y=-2), dict(sc=.84, halo=.05), dict(sc=1.12, open=1., halo=1.3, eye=1.4, mouth=.9, y=5, r=.1), dict(sc=1.2, open=1.3, halo=1.8, mouth=1.2, y=7), dict(sc=1.22, open=1.35, halo=1.9, r=-.05), dict(sc=1.19, halo=1.6, r=.05), dict(sc=1.14, open=1.1, halo=1.2, mouth=.8), dict(sc=1.07, open=.8, halo=.8, mouth=.4, eye=1.1, y=4), dict(sc=1.02, open=.5, halo=.5, mouth=.2, r=0., eye=1., y=1), None)
def cast(i): return idle(0) if i in (0, 11) else figure(CT[i], t=i / 12, bits=orbit(i / 12, 1 + .3 * (CT[i]['sc'] - 1) * 4))
HT = steps(BASE, dict(x=6, y=2, r=.35, open=.8, halo=.7, eye=.3, mouth=.7, sq=.95), dict(x=13, y=3, r=.7, open=1., halo=.9, eye=.2, mouth=.9), dict(x=11, y=0, r=.4, open=.7, halo=.5, eye=.5, mouth=.5, sq=1.), dict(x=6, y=-1, r=.05, open=.5, halo=.4, eye=.8, mouth=.3), dict(x=3, r=-.06, eye=1., mouth=.2), dict(x=1, y=0, r=0., open=.38), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, bits=[(-20 + k * 14 + i * (k - 1) * 6, -70 + (k * 17) % 34 + i * i * 4, 2.6 - .2 * i) for k in range(5)] if i < 5 else orbit(i / 12))
def death(i):                                                   # it goes out all at once
    if i < 2: return hurt(i)
    if i < 7: k = i - 2; return figure(BASE, x=10 - k * 2, y=(2, 4, 6, 7, 7)[k], sc=(1.02, .92, .84, .74, .62)[k], open=(1., 1.2, 1.4, 1.6, 1.8)[k], halo=(.9, .6, 1., 1.5, 2.2)[k], eye=(1.4, 1.3, .8, .5, .3)[k], mouth=(1., 1.2, .8, .4, .2)[k], r=(.3, .1, -.1, .1, -.1)[k], t=i / 12, bits=orbit(i / 12, (1., .8, .6, .4, .25)[k]))
    k = i - 7; f = Fig(); o = (CX + 2, GROUND - 53)
    if k < 6:
        R = (40, 56, 58, 50, 38, 24)[k]; f.glow(blast(o[0], o[1], R, (2.4, 1.5, .95, .6, .4, .25)[k], k + 5, .92), CORE); d = np.hypot(X - o[0], Y - o[1])
        if k < 5: f.glow(np.where(np.abs(d - 34 - k * 12) < 1.8 - .25 * k, 1. - .18 * k, 0), CORE)
        for j in range(12): a = j * tau / 12 + .2; v = 9 + 5 * ((j * 5) % 3); q = k + 1.6; x, y = o[0] + math.cos(a) * v * q, o[1] + math.sin(a) * v * q * .8 + q * q * 1.3; f.orb(x, min(GROUND, y), max(.8, 4 - .3 * k - (j % 3) * .6), max(.8, 3.4 - .3 * k), ROCK, .1)
    if 2 <= k < 9: f.smoke([(o[0] + math.cos(j * 2.4) * (10 + 4 * k), o[1] - k * 3 + math.sin(j * 1.9) * (8 + 3 * k), max(0, 8 - 1.1 * abs(k - 3)), .8) for j in range(8)], ramp('1c1028', '34203e', '543a58', '7a5a74'), seed=k)
    f.gone = 9 if i == 16 else 0; return f
def nova(i): return figure(HT[2], t=0, bits=orbit(0)) if i == 0 else death(i + 1)         # when nobody has stopped it in time
CLIPS = dict(idle=(idle, 24), nova=(nova, 16), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], nova=[6])
