"""Enjambre Abisal: a thousand of them, and they have agreed on one face."""
import kit; CANVAS = (240, 146, 146, 128); kit.canvas(*CANVAS)
from kit import *
BODY = ramp('0a0616', '1c1034', '3a1f5c', '6a3a8a'); WING = ramp('1a3a5a', '3f86a8', '9fe0e8', 'f0ffff'); GLOW_ = ramp('3a0f38', '9a1f7c', 'f03a9e', 'ff9ad0', 'ffffff')
PALETTE = BODY + WING
rng = np.random.default_rng(11); N = 132
A0 = rng.uniform(0, tau, N); R0 = np.sqrt(rng.uniform(.02, 1, N)); SP = rng.integers(1, 3, N) * rng.choice([-1, 1], N); PH = rng.uniform(0, tau, N); SZ = rng.uniform(1.6, 2.6, N)
def skull(k):                                                   # where each of them goes when they make the face: rim, cheeks, brow, teeth; never the eyes nor the mouth
    out = []; g = np.random.default_rng(5)
    while len(out) < N:
        x, y = g.uniform(-31, 31), g.uniform(-36, 34); rim = (x / 29) ** 2 + ((y + 6) / 30) ** 2 < 1 or (abs(x) < 17 and 10 < y < 31); eye = ((abs(x) - 12) / 8.6) ** 2 + ((y + 4) / 8.4) ** 2 < 1; nose = abs(x) < 3 and 8 < y < 14; mouth = abs(x) < 14 and 17 < y < 26
        if rim and not eye and not nose and not mouth: out.append((x, y))
    return np.array(out)
FACE = skull(0)
#  cloud: centre, radii; face: how much they agree; stream: a list of points they pour along; n: how many are left
BASE = dict(c=(0, -58), rad=(34, 32), face=.95, open=0., stream=None, sk=0., n=N, t=0., eye=1., tilt=0., sc=1.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); t = p['t']; cx, cy = CX + p['c'][0], GROUND + p['c'][1]; k = p['face']; c, s = math.cos(p['tilt']), math.sin(p['tilt']); n = int(p['n'])
    a = A0 + SP * tau * t; wob = 1 + .16 * np.sin(PH + tau * t * 2); ox, oy = np.cos(a) * R0 * p['rad'][0] * wob * 1.15, np.sin(a) * R0 * p['rad'][1] * wob * 1.1; fx, fy = FACE[:, 0] * p['sc'], (FACE[:, 1] + (FACE[:, 1] > 15) * 13 * p['open']) * p['sc']; jx, jy = 1.7 * np.sin(PH + tau * t * 3), 1.7 * np.cos(PH * 1.7 + tau * t * 3); x = ox * (1 - k) + (fx + jx) * k; y = oy * (1 - k) + (fy + jy) * k; x, y = cx + x * c - y * s, cy + x * s + y * c
    if p['stream']:
        S = [(CX + u, GROUND + v) for u, v in p['stream']]; w = p['sk']; q = (np.arange(N) / N + t * .4) % 1; P = curve(S, q); sp = 7 + 5 * np.sin(q * math.pi); x = x * (1 - w) + (P[:, 0] + np.sin(PH) * sp) * w; y = y * (1 - w) + (P[:, 1] + np.cos(PH * 1.3) * sp) * w
    y = np.minimum(y, GROUND - 1); hz = np.zeros((H, W))
    for i in range(n): d = np.hypot((X - x[i]) / 10, (Y - y[i]) / 10); hz += np.where(d < 1, np.maximum(0, 1 - d) ** 1.5, 0)          # the dark between them
    m = hz > .95; f.part(m, BODY, np.clip((hz - .95) * .08 + .10 + .12 * (noise(X * .2 + t * 4, Y * .2, 3) - .5), 0, .5), .8); f.solid |= m
    order = np.argsort(y[:n])
    for i in order:                                             # each one: a body, two wings that beat, a light
        x0, y0, r = x[i], y[i], SZ[i]; up = math.sin(PH[i] + tau * t * 6 + i) > 0; dx, dy = X - x0, Y - y0; b = (dx / (r * 1.3)) ** 2 + (dy / (r * .72)) ** 2 < 1; f.ink(b, BODY, .95 - (dy + dx * .4) / r * .25 - (.22 if i % 3 else 0), .3); w = np.abs(dx - r * .5 - dy * .4) + np.abs(dy + r * (1.25 if up else .2)) * (.8 if up else 1.6) < r * .62; f.ink(w, WING, np.full((H, W), (.60 if i % 2 else .40) if up else .22), 0)
        if i % 4 == 0: f.glow(np.where((np.abs(dx + r) < .8) & (np.abs(dy) < .8), .8, 0), GLOW_)
    if k > .5 and p['eye'] > 0:
        for sd in (-1, 1): ex, ey = sd * 12 * p['sc'], -4 * p['sc']; zx, zy = cx + ex * c - ey * s, cy + ex * s + ey * c; e = ((X - zx) / 8.4) ** 2 + ((Y - zy) / 8.) ** 2 < 1; f.flat(e & f.solid, BODY[0]); d = np.hypot(X - zx + 1., (Y - zy) * 1.1); f.glow(np.where(d < 4.4 * p['eye'], (k - .3) * 1.5 * (1.15 - d / 5.4), 0), GLOW_)
        mo = p['open']; zx, zy = cx - (21 + 6 * mo) * p['sc'] * s, cy + (21 + 6 * mo) * p['sc'] * c; e = ((X - zx) / 14) ** 2 + ((Y - zy) / (4 + 7 * mo)) ** 2 < 1; f.flat(e & f.solid, BODY[0]); f.glow(np.where(e & f.solid & (np.abs(Y - zy) < 1 + 4 * mo), .3 + .4 * mo, 0), GLOW_)
    f.p = p; return f
def idle(i): t, b, l, l2, l3 = sway(i); return figure(t=t, c=(0 + 1.5 * l, -58 - 2.4 * b), face=.94 + .05 * l2, open=.12 + .12 * max(0, l3), eye={13: .4, 14: 0, 15: .5}.get(i, 1.), tilt=.03 * l2)
AT = steps(BASE, None, dict(c=(5, -62), face=.8, open=.3), dict(c=(12, -66), face=.55, open=.6, rad=(28, 26)), dict(c=(15, -67), face=.3, rad=(24, 22), stream=[(16, -70), (6, -74), (-6, -70), (-16, -62)], sk=.3), dict(sk=.95, stream=[(6, -74), (-26, -72), (-56, -52), (-84, -28)], face=0.), dict(sk=1., stream=[(-20, -78), (-52, -66), (-82, -40), (-100, -14)]), dict(sk=.9, stream=[(-70, -20), (-52, -46), (-26, -58), (0, -60)], c=(-14, -56), rad=(30, 26)), dict(sk=.4, c=(-8, -57), face=.35, rad=(34, 30)), dict(sk=0., c=(-3, -58), face=.75, open=.2), None)
def attack(i): return idle(0) if i in (0, 9) else figure(AT[i], t=i / 12)
CT = steps(BASE, None, dict(face=.6, rad=(30, 28)), dict(face=.2, rad=(22, 20)), dict(face=0., rad=(14, 14)), dict(rad=(34, 32), face=.3), dict(rad=(46, 40), face=.8, sc=1.2, open=.7), dict(face=1., sc=1.34, open=1.1, c=(0, -62)), dict(open=1.2, sc=1.36), dict(open=.9, sc=1.28), dict(open=.5, sc=1.14, face=.9), dict(open=.2, sc=1.03, c=(0, -58), rad=BASE['rad']), None)
def cast(i): return idle(0) if i in (0, 11) else figure(CT[i], t=i / 12)
HT = steps(BASE, dict(c=(7, -60), face=.45, rad=(44, 40), eye=.5, open=.6), dict(c=(12, -62), face=.12, rad=(56, 48), eye=0), dict(c=(10, -60), face=.25, rad=(48, 42)), dict(c=(6, -58), face=.6, rad=(38, 34), eye=.6, open=.3), dict(c=(3, -58), face=.8, eye=.9), dict(c=(1, -58), face=.9, eye=1., open=.15), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12)
def death(i):
    if i < 2: return hurt(i)
    k = i - 2; q = min(1, k / 9); P = dict(c=(6, -60 + 34 * max(0, q - .35)), face=max(0, .8 - abs(k - 1) * .35) if k < 4 else 0, rad=(30 + 40 * q, 30 - 8 * q), n=N * (1 - q) ** .8, open=1.2 if k < 3 else 0, eye=1.2 if k < 3 else 0, t=i / 12)
    f = figure(P); g = np.random.default_rng(3)
    for j in range(int(46 * min(1, k / 6))): x = CX + 6 + g.uniform(-52, 52); f.part(((X - x) / 3) ** 2 + ((Y - GROUND + g.uniform(0, 4)) / 1.7) ** 2 < 1, BODY, np.full((H, W), .5 + .3 * (j % 2)), 0)
    f.gone = {13: .15, 14: .45, 15: .85, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5])
