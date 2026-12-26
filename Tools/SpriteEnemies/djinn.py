"""Genio de la Lámpara: three wishes, like in the story. The story leaves out who pays."""
import kit; CANVAS = (224, 146, 134, 130); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('1a0c3a', '3c1f7a', '6a3fc0', 'a070ea', 'd8b0ff'); MISTY = ramp('1f1250', '3f2490', '6d48c8', 'a784ee', 'dcc4ff'); GOLD = ramp('3a1c14', '8a4f24', 'd3922f', 'f8d25e', 'fff3b0'); RED = ramp('3f0d1e', '86202d', 'cc443b', 'f28a5c'); HAIR = ramp('0c0818', '1f1836', '3d3264'); WISH = ramp('5a2a08', 'c8741a', 'ffc632', 'fff39a', 'ffffff')
PALETTE = SKIN + MISTY + GOLD + RED + HAIR
BASE = dict(x=0, y=0, ch=(-2, -70), head=(-6, -90, 0.), tail=[(0, -58), (12, -42), (4, -28), (14, -17), (6, -10)], armF=[(-15, -76), (-26, -68), (-24, -57), (-9, -60)], armB=[(13, -76), (24, -68), (20, -58), (5, -62)], grin=.35, eye=1., t=0., wish=0., wc=(-30, -92), kind=0, lamp=0., thin=0.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; at = lambda q: (ox + q[0], oy + q[1]); t = p['t']
    # the lamp stays on the floor
    lx, ly = CX + 4, GROUND - 5; k = p['lamp']; c, s = math.cos(k), math.sin(k); L = lambda a, b: (lx + a * c - b * s, ly + a * s + b * c)
    f.limb([L(9, -2), L(18, -8), L(21, -1), L(13, 3)], (1.6, 1.6, 1.6, 1.4), GOLD, -.05, n=24); f.form([L(-13, -3), L(-6, -6), L(5, -6), L(13, -3), L(10, 3), L(0, 5.6), L(-8, 3)], GOLD, 5, .06); f.form([L(-10, -3), L(-18, -6), L(-25, -10) + (1,), L(-22, -4), L(-14, 1.4)], GOLD, 3, .1); f.form([L(-6, 5), L(6, 5), L(9, 8), L(-9, 8)], GOLD, 2, -.05)
    for j in range(3): f.orb(*L(-5 + j * 5, 0), 1.4, 1.4, RED, .2)
    def arm(P, lo):
        P = [at(q) for q in P]; f.limb(P, (6.6, 5.6, 4.8, 4.), SKIN, lo, n=34); z, z2 = curve(P, .74), curve(P, .90); f.limb([z, z2], (5.6, 5.), GOLD, lo + .1, lambda q, d: .16 * (np.sin(q * 14) > 0), n=10); e = P[-1]; a = math.atan2(P[-1][1] - P[-2][1], P[-1][0] - P[-2][0]); f.orb(e[0], e[1], 4.6, 4.4, SKIN, lo + .08)
        for j in range(4): b = a + (j - 1.5) * .42 * p.get('open', .7); f.limb([e, (e[0] + math.cos(b) * 5, e[1] + math.sin(b) * 5), (e[0] + math.cos(b + .25) * 8.6, e[1] + math.sin(b + .25) * 8.6)], (1.8, 1.6, .7), SKIN, lo + .1, n=12)
    arm(p['armB'], -.16)
    # smoke instead of legs
    T = [at(p['tail'][0]), at(p['tail'][1]), at(p['tail'][2]), at(p['tail'][3]), L(-23, -10)]; m, q, d = f.limb(T, (13, 11.5, 8.6, 5.6, 1.6), MISTY, .0, lambda q, d: .22 * np.sin(q * 17 - tau * t * 2 + d * 4) + .1 * (noise(X * .2, Y * .2 + t * 6, 5) - .5), n=70)
    for j in range(4): z = curve(T, (.18 + j * .2 + t * .2) % .9); sd = 1 if j % 2 else -1; f.orb(z[0] + sd * (9 - j * 1.4), z[1], 4.4 - j * .6, 3.6 - j * .5, MISTY, .06)
    # torso, sash, jewels
    cx, cy = at(p['ch']); w = at(p['tail'][0]); f.form([(cx - 18, cy - 7), (cx - 9, cy - 13), (cx + 7, cy - 13), (cx + 17, cy - 7), (cx + 14, cy + 4), (w[0] + 11, w[1] - 1), (w[0], w[1] + 3), (w[0] - 11, w[1] - 1), (cx - 15, cy + 4)], SKIN, 9, .05); f.stroke([(cx - 1, cy - 6), (cx - .5, cy + 1), (w[0], w[1] - 6)], SKIN[1], .7); f.stroke([(cx - 12, cy + 2), (cx - 6, cy + 4), (cx - 1, cy + 1), (cx + 5, cy + 4), (cx + 11, cy + 2)], SKIN[1], .7)
    f.limb([(w[0] - 11, w[1] - 1), (w[0], w[1] + 2.4), (w[0] + 11, w[1] - 1)], (4.6, 5., 4.6), RED, .06, lambda q, d: .14 * np.sin(q * 26 + d * 4), n=26); f.orb(w[0] - 2, w[1] + 2, 3.4, 3.4, GOLD, .12); f.limb([(cx - 12, cy - 10), (cx - 1, cy - 3.6), (cx + 11, cy - 10)], (2.3, 2.8, 2.3), GOLD, .1, lambda q, d: .18 * (np.sin(q * 40) > 0), n=30); f.orb(cx - 1, cy - 1, 2.6, 2.8, RED, .22)
    # head
    hx_, hy_ = at(p['head'][:2]); h = p['head'][2]; hc, hs = math.cos(h), math.sin(h); Q = lambda a, b: (hx_ + a * hc - b * hs, hy_ + a * hs + b * hc); g = p['grin']
    f.limb([Q(2, -11), Q(6, -22), Q(16, -25), Q(24, -15 + 2 * math.sin(tau * t))], (4., 3.6, 3., .7), HAIR, .1, lambda q, d: .14 * np.sin(d * 6 + q * 9), n=30); f.limb([Q(1, -9), Q(4, -16)], (3.4, 3.), GOLD, .1, n=8)
    f.form([Q(9, -4), Q(20, -12) + (1,), Q(12, 3)], SKIN, 2, -.02); m = f.form([Q(-10, -5), Q(-5, -12), Q(4, -12.6), Q(10, -6), Q(9, 4), Q(3, 9), Q(-4, 10), Q(-9, 5)], SKIN, 8, .08); f.form([Q(-8, -5), Q(-18, -10) + (1,), Q(-9, 1)], SKIN, 2, .05)
    f.eye(*Q(-5.6, -2.4), 2.9, 2.6, WISH, p['eye'], .34, SKIN[0], cut=m); f.eye(*Q(2.6, -2.4), 3.1, 2.7, WISH, p['eye'], -.34, SKIN[0], cut=m); f.form([Q(-10, -4.6), Q(-5, -7.4), Q(-1.4, -3.6), Q(3, -7.4), Q(8.6, -5), Q(3, -5.4), Q(-1.4, -1.6), Q(-5, -5.4)], HAIR, 2, .2)
    U, V = (X - hx_) * hc + (Y - hy_) * hs, -(X - hx_) * hs + (Y - hy_) * hc; u = (U + 1.6) / 6.4; mm = m & (np.abs(u) < 1) & (V > 3.2 - 1.4 * u ** 2) & (V < 4. - 1.4 * u ** 2 + 4.6 * g * np.sqrt(np.clip(1 - u * u, 0, 1)) + .4); f.flat(mm, SKIN[0]); f.ink(mm & (np.abs((U / 2.2) % 1 - .5) < .38) & (V < 5.4 - 1.4 * u ** 2 + 1.5 * g), GOLD, np.full((H, W), .97), 0)
    f.form([Q(-5, 8), Q(2, 8), Q(0, 13), Q(-4, 21) + (1,), Q(-5, 13)], HAIR, 3, .14); f.orb(*Q(11.6, 5.6), 1.7, 2.1, GOLD, .15)
    arm(p['armF'], .06)
    if p['wish'] > 0: wish(f, ox + p['wc'][0], oy + p['wc'][1], p['wish'], p['kind'], t)
    f.p = p; return f
def wish(f, x, y, k, kind, t):                                  # what it is about to give, in its own light
    d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x); r = 11 * min(1.2, k); hot = np.where(np.abs(d - r) < 1.1, .85, 0) + np.where((d < r + 6) & (d > r + 1.6) & (np.abs((an * 6 / tau + t) % 1 - .5) < .10), .7, 0)
    u, v = (X - x) / r, (Y - y) / r; g = ((np.abs(u) < .12) & (v > -.65) & (v < .25)) | ((np.abs(v - .25) < .10) & (np.abs(u) < .36)) | ((np.abs(u) < .08) & (v > .2) & (v < .62)); f.glow(np.maximum(hot, np.where(g, 1., 0)) * min(1, k), WISH)
def tl(t, a=2.5): return [(0, -58), (12 + a * math.sin(tau * (t - .1)), -42), (4 + a * 1.4 * math.sin(tau * (t - .25)), -28), (14 + a * math.sin(tau * (t - .4)), -17), (6, -10)]
def idle(i):
    t, b, l, l2, l3 = sway(i); y = 2.4 * b
    return figure(t=t, ch=(-2, -70 - y), head=(-6 - .6 * l, -90 - y * 1.1, .03 * l2), tail=[(0, -58 - y)] + tl(t)[1:], armF=[(-15, -76 - y), (-26, -68 - y), (-24, -57 - y - .5 * l), (-9, -60 - y - .5 * l)], armB=[(13, -76 - y), (24, -68 - y), (20, -58 - y), (5, -62 - y)], grin=.32 + .10 * l3, eye={18: .4, 19: .1, 20: .5}.get(i, 1.))
AT = steps(BASE, None, dict(ch=(0, -71), head=(-2, -91, .1), armF=[(-13, -78), (-22, -86), (-18, -96), (-10, -102)], open=.4, tail=[(1, -59), (10, -44), (6, -28), (14, -17), (6, -10)]), dict(ch=(5, -72), head=(5, -92, .2), armF=[(-8, -79), (-8, -94), (4, -103), (16, -106)], armB=[(20, -76), (31, -70), (36, -60), (36, -49)], tail=[(3, -60), (8, -45), (8, -30), (13, -18), (6, -10)], eye=1.2, grin=.6), dict(ch=(7, -72), head=(8, -92, .24), armF=[(-6, -80), (-3, -96), (11, -105), (24, -105)]), dict(ch=(-18, -62), head=(-31, -78, -.2), armF=[(-30, -66), (-46, -64), (-60, -54), (-72, -42)], armB=[(-4, -70), (6, -82), (16, -90), (28, -92)], tail=[(-12, -50), (6, -42), (14, -30), (18, -18), (6, -10)], grin=1., eye=1.4, open=1.2), dict(ch=(-20, -60), head=(-33, -75, -.24), armF=[(-32, -62), (-46, -54), (-56, -42), (-62, -29)], tail=[(-14, -49), (4, -42), (16, -30), (19, -18), (6, -10)]), dict(ch=(-13, -65), head=(-22, -83, -.1), armF=[(-26, -70), (-40, -62), (-46, -50), (-46, -38)], armB=[(2, -72), (14, -74), (22, -70), (28, -62)], tail=[(-8, -54), (8, -42), (10, -29), (16, -17), (6, -10)], grin=.6, open=.8), dict(ch=(-7, -69), head=(-12, -88, -.02), armF=[(-20, -75), (-32, -66), (-32, -54), (-22, -50)], armB=[(8, -75), (20, -70), (20, -60), (10, -58)], tail=[(-3, -57), (11, -42), (6, -28), (15, -17), (6, -10)], eye=1., grin=.4, open=.7), dict(ch=(-3, -70), head=(-7, -90, .02), armF=BASE['armF'], armB=BASE['armB'], tail=BASE['tail']), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12)
    if i in (4, 5): sweep(f, CX - 22, GROUND - 64, 56, (4.9, 3.7)[i - 4], (2.8, 2.3)[i - 4], 12, (1., .6)[i - 4], ARCANE)
    return f
CT = steps(BASE, None, dict(armF=[(-15, -76), (-27, -70), (-31, -60), (-30, -50)], armB=[(13, -76), (24, -70), (28, -60), (28, -50)], open=.4, eye=.6), dict(armF=[(-15, -77), (-28, -74), (-36, -80), (-35, -90)], armB=[(13, -77), (25, -72), (34, -74), (38, -82)], wish=.3, open=.9, eye=1.), dict(wish=.7, armF=[(-15, -78), (-28, -78), (-38, -86), (-38, -97)], wc=(-41, -110)), dict(wish=1.05, ch=(-2, -73), head=(-7, -93, -.06), grin=.8, eye=1.35, armF=[(-15, -79), (-28, -80), (-38, -88), (-38, -98)], armB=[(13, -79), (26, -76), (36, -80), (42, -90)], tail=[(0, -61), (13, -44), (3, -29), (14, -17), (6, -10)]), dict(wish=1.2, wc=(-41, -111), grin=1.), dict(wish=1.15), dict(wish=1., wc=(-54, -100), armF=[(-16, -78), (-30, -76), (-42, -78), (-50, -84)], head=(-9, -92, -.1)), dict(wish=.75, wc=(-72, -80), armF=[(-17, -76), (-32, -72), (-45, -68), (-56, -66)], ch=(-5, -71), grin=.9), dict(wish=.4, wc=(-88, -60), armF=[(-17, -76), (-32, -70), (-43, -62), (-53, -58)]), dict(wish=0., armF=[(-15, -76), (-28, -68), (-30, -58), (-20, -56)], armB=[(13, -76), (24, -69), (23, -58), (11, -58)], ch=(-3, -70), head=(-6, -90, 0.), grin=.5, eye=1., tail=BASE['tail'], open=.7), None)
def cast(i): return idle(0) if i in (0, 11) else figure(CT[i], t=i / 12)
HT = steps(BASE, dict(ch=(5, -70), head=(9, -88, .34), armF=[(-8, -76), (-20, -80), (-30, -78), (-38, -70)], armB=[(19, -74), (30, -78), (38, -86), (40, -96)], eye=.25, grin=.05, tail=[(4, -57), (18, -44), (4, -30), (13, -17), (6, -10)], open=1.2), dict(ch=(12, -67), head=(19, -83, .55), armF=[(-1, -74), (-14, -82), (-27, -84), (-38, -80)], armB=[(26, -70), (35, -78), (40, -89), (36, -99)], eye=.12, tail=[(9, -54), (24, -44), (6, -31), (12, -17), (6, -10)]), dict(ch=(9, -69), head=(13, -87, .32), armF=[(-4, -75), (-16, -78), (-28, -76), (-37, -68)], armB=[(23, -73), (34, -76), (43, -82), (49, -90)], eye=.5, tail=[(6, -56), (20, -44), (5, -30), (13, -17), (6, -10)]), dict(ch=(2, -71), head=(-1, -91, .05), armF=[(-11, -77), (-23, -71), (-27, -60), (-20, -52)], armB=[(17, -76), (28, -70), (30, -59), (22, -54)], eye=.8, grin=.2, tail=[(3, -58), (9, -43), (6, -28), (14, -17), (6, -10)]), dict(ch=(-3, -71), head=(-8, -91, -.05), armF=BASE['armF'], armB=BASE['armB'], eye=1., grin=.3, tail=BASE['tail'], open=.7), dict(ch=(-2, -70), head=(-6, -90, 0.)), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12)
def death(i):                                                   # back to the lamp, all of him
    if i < 2: return hurt(i)
    k = i - 2; q = min(1, k / 7); e = q * q; m = lambda a, b: (a + (-19 - a) * e, b + (-15 - b) * e); f = Fig() if k >= 8 else None
    if k < 8:
        P = dict(HT[2]) if k == 0 else dict(BASE, armF=[(-13, -80), (-20, -92), (-16, -104), (-8, -112)], armB=[(13, -80), (21, -92), (19, -104), (12, -112)], open=1.3, eye=1.4, grin=1.2); s = 1 - .82 * e; g = figure({**P, 'tail': [m(0, -56), m(14, -40), m(2, -26), m(8, -16), (6, -10)]}, t=i / 7, x=0)
        if k > 0:                                               # everything but the lamp is sucked in: the figure is redrawn smaller and longer
            cx, cy = CX - 19, GROUND - 15; sx, sy = max(.10, 1 - 1.05 * q ** 1.3), max(.14, 1.08 - .95 * q ** 2.2); xs = np.clip(((X - cx) / sx + cx + 9 * np.sin((Y - cy) * .09 + i) * q).astype(int), 0, W - 1); ys = np.clip(((Y - cy) / sy + cy).astype(int), 0, H - 1); lamp = figure(BASE, lamp=.10 * (-1) ** i); keep = (Y > GROUND - 16) & (np.abs(X - CX - 2) < 30)
            for nme in ('rgb', 'solid', 'light', 'lit'): a = getattr(g, nme); setattr(g, nme, np.where(keep[..., None] if a.ndim == 3 else keep, getattr(lamp, nme), a[ys, xs]))
            g.solid[(Y > GROUND - 14) & ~keep] = False; g.lit[(Y > GROUND - 14) & ~keep] = False
            if k > 3: f2 = Fig(); f2.smoke([(cx + math.cos(j * 1.3 + i) * 12 * (1 - q), cy - 6 - j * 5 * (1.2 - q), 3.4, .95) for j in range(5)], MISTY, seed=i); g.air |= f2.air; g.airrgb = np.where(f2.air[..., None], f2.airrgb, g.airrgb)
        f = g
    else:
        lx, ly = CX + 4, GROUND - 5; g = figure(BASE, lamp=(.16, -.10, .05, 0, 0, 0, 0)[min(k - 8, 6)]); keep = (Y > GROUND - 17) & (np.abs(X - CX - 2) < 30); T = [(CX + a, GROUND + b) for a, b in BASE['tail']]; f = Fig(); figure_lamp(f, (.16, -.10, .05, 0, 0, 0, 0)[min(k - 8, 6)])
        if k < 11: f.smoke([(CX - 22 - j * 2, GROUND - 17 - j * 5 - (k - 8) * 3, 2.8 - .5 * (k - 8), .95) for j in range(3)], MISTY, seed=i)
    f.gone = {12: .10, 13: .30, 14: .55, 15: .85, 16: 9}.get(i, 0); return f
def figure_lamp(f, k):
    lx, ly = CX + 4, GROUND - 5; c, s = math.cos(k), math.sin(k); L = lambda a, b: (lx + a * c - b * s, ly + a * s + b * c)
    f.limb([L(9, -2), L(18, -8), L(21, -1), L(13, 3)], (1.6, 1.6, 1.6, 1.4), GOLD, -.05, n=24); f.form([L(-13, -3), L(-6, -6), L(5, -6), L(13, -3), L(10, 3), L(0, 5.6), L(-8, 3)], GOLD, 5, .06); f.form([L(-10, -3), L(-18, -6), L(-25, -10) + (1,), L(-22, -4), L(-14, 1.4)], GOLD, 3, .1); f.form([L(-6, 5), L(6, 5), L(9, 8), L(-9, 8)], GOLD, 2, -.05); [f.orb(*L(-5 + j * 5, 0), 1.4, 1.4, RED, .2) for j in range(3)]
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
