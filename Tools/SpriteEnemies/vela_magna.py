"""Cirio Pascual: so big, and so close to the forge, that it has gone soft. It nods, it catches itself, and it goes on with the sermon."""
import kit; CANVAS = (312, 190, 186, 170); kit.canvas(*CANVAS)
from kit import *
WAX = ramp('2e1c44', '6c5080', 'ad8ea4', 'e2cab8', 'fbecd0', 'fffdf2'); WARM = ramp('8a3a3a', 'd8804a', 'ffc070', 'ffe6a4', 'fffbe0'); BLUE = ramp('121a4c', '26409a', '4c7cd8', '9cc8f6'); GOLD = ramp('5a2a10', 'b4741c', 'eebc40', 'fff0a0'); RED = ramp('4a0820', 'a01830', 'e2443e', 'ff9a78'); PIT = ramp('0a0410', '2c0c18', '5c1c1a'); FLAME = ramp('8a1c20', 'e24a1c', 'ff9a2c', 'ffd868', 'fff8d0', 'ffffff'); SOOT = ramp('241c30', '3e344c', '5e5470', '86809a')
PALETTE = WAX + WARM + BLUE + GOLD + RED + PIT + SOOT
#  sp: the four points of its spine, from the puddle to the wick; wd: how thick it is; fl: how high the flame is; fb: where the flame bends; jaw; hair: how far the tips of its two curtains of wax are from hanging straight; coat: how much of it the new wax covers; pud: how wide the puddle is; cups: the small ones that follow it; gut: the glow that is seen through it
SP = ((0., 0.), (-1., -26.), (1., -52.), (0., -76.))
BASE = dict(x=0., sp=SP, wd=1.2, fl=1., fb=(0., 0.), jaw=.45, eyes=.74, brow=.5, look=(-1.4, .4), hair=(0., 0.), coat=0., pud=1., cups=1., t=0., gut=1., late=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); pts = [(CX + p['x'] + a, GROUND + b) for a, b in p['sp']]; wd = p['wd']; tall = -p['sp'][3][1]; long = sum(math.dist(pts[k], pts[k + 1]) for k in range(3)) / 76
    def Q(q):                                                      # u across, h up its own spine: the whole candle is one soft thing
        h = q[1] / 76; e = min(1, max(0, h)); c = curve(pts, e); a, b = curve(pts, max(0, e - .04)), curve(pts, min(1, e + .04)); tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1; tx, ty = tx / L, ty / L; o = (h - e) * 76 * max(.4, min(1.2, long)); return (float(c[0] - ty * q[0] * wd + tx * o), float(c[1] + tx * q[0] * wd + ty * o)) + tuple(q[2:])
    P = lambda *L: [Q(q) for q in L]; a, b = curve(pts, .92), curve(pts, 1.); up = math.atan2(b[0] - a[0], a[1] - b[1]); fa, fb_ = curve(pts, .62), curve(pts, .82); rot = math.atan2(fb_[0] - fa[0], fa[1] - fb_[1]); top = Q((0, 76)); hotd = np.hypot(X - top[0], Y - top[1])
    def wax(m, R, lo=0., warm=1.): v = relief(m, R) + lo; f.part(m, WAX, v); g = 1.16 - hotd / (21 + 5 * p['fl']) + (BAYER - .5) * .30; f.ink(m & (g > .22) & (p['gut'] > .2) & (warm > 0), WARM, v + .02 + .25 * np.clip(g, 0, 1)); return m
    def drop(L, w, lo=0., warm=1.): wax(tube(L, w, 34)[0], 3.4, lo, warm)
    # the puddle it slides on, and the small ones that came for company
    w = p['pud']; x0 = CX + p['x']
    m = ring([(x0 - 35 * w, GROUND + .6), (x0 - 33 * w, GROUND - 3), (x0 - 22 * w, GROUND - 5), (x0 - 6, GROUND - 7), (x0 + 12, GROUND - 7), (x0 + 28 * w, GROUND - 5.4), (x0 + 41 * w, GROUND - 3.6), (x0 + 46 * w, GROUND + .6), (x0, GROUND + .7)]); wax(m, 4, .02, 0); f.stroke([(x0 + 14 * w, GROUND - 3), (x0 + 27 * w, GROUND - 3.6), (x0 + 38 * w, GROUND - 1.8)], WAX[1], .6, m)
    def cup(x, k, n):
        x, y = x0 + x * w, GROUND - 1 - k; ln = p['late'] * .5; f.slab([(x - 4.4, y - 8), (x + 4.4, y - 8), (x + 3.4, y), (x - 3.4, y)], RED, .60, .3, -.3); f.stroke([(x - 2.6, y - 6.6), (x - 2.2, y - 2)], RED[3], .6); f.stroke([(x - 4.4, y - 8), (x + 4.4, y - 8)], GOLD[2], .7); g = p['cups']
        if g > .1: f.glow(np.where(np.hypot((X - x) / 3., (Y - y + 4.4) / 2.6) < 1, .42 * g, 0), FLAME); f.glow(tongue(x + .5, y - 8, (7.4 + 1.4 * math.sin(tau * p['t'] * 3 + n)) * g, 2.5, 1.2 * ln, p['t'] * 3 + n * .3) * ~f.solid, FLAME)
        else: f.stroke([(x, y - 8), (x + .4, y - 10)], SOOT[0], .7, np.ones((H, W), bool))
    cup(33, 1.6, 1); cup(23, 4, 2)
    # two curtains of wax that have come down from the rim, as long hair: they hang by themselves, whatever the candle does
    def hair(s, sway_, lo, long_):
        r, r2 = Q((s * 13.4, 75)), Q((s * 18.6, 75)); sh = min(1, .25 + tall / 90)
        def d(k, l, u): e = Q((s * (18.4 + u / wd), 75 - l * long_ * sh * 76 / max(20, 76 * long))); g = (r2[0] + s * u, r2[1] + l * long_ * sh); z = .42 * min(1, k * 1.4); return (e[0] * (1 - z) + g[0] * z + (sway_ * 1.5 + p['late'] * .8) * k * k, min(GROUND - 1, e[1] * (1 - z) + g[1] * z - abs(sway_) * k * k * .35))
        wax(ring([r, (r2[0] - s * 1, r2[1] - 1), d(.2, 8, 3), d(.45, 20, 4.4), d(.7, 32, 5), d(.9, 41, 5.4), d(1., 45, 3.4), d(.95, 41, 1.4), d(.8, 34, .4), d(.82, 37, -1), d(.78, 36, -2.6), d(.66, 27, -3), d(.56, 24, -4.4), d(.52, 27, -5.6), d(.44, 22, -6.4), d(.25, 11, -5.4)]), 4, lo)
        for u, l0, l1 in ((1.6, 6, 32), (-2.4, 8, 24)): f.stroke([d(l0 / 45, l0, u), d(l1 / 45, l1, u + .8)], WAX[2] if lo > -.05 else WAX[1], .6)
        f.stroke([d(.2, 9, 1.4 if s < 0 else -1), d(.6, 27, 2.8 if s < 0 else .4)], WAX[5] if s < 0 else WAX[4], .7)
    # the trunk: a cylinder that is no longer one
    B = P((-27, -1), (-20, 5), (-15.6, 14), (-14.6, 30), (-15.4, 46), (-16.4, 60), (-17.6, 70), (-15, 77), (-6, 74.6), (3, 75.6), (10, 73.4), (16, 77.6), (18, 70), (16.6, 58), (16, 44), (15, 28), (16.6, 13), (22, 5), (30, -1)); B = [(x, min(GROUND + .8, y)) for x, y in B]; body = wax(ring(B), 13, .03)
    # what somebody painted on it with a lot of care: a band that goes round and round
    for h in (8, 25):
        L = [(-15.4 - (5 if h < 12 else 0), h + 1), (-7, h - 1.6), (3, h + 1), (15 + (3 if h < 12 else 0), h + 8)]; U = [(x, y + 6.4) for x, y in L][::-1]; m = ring([(*q, 1) if k in (0, 3, 4, 7) else q for k, q in enumerate(P(*L, *U))]) & body; f.ink(m, BLUE, .74 - .024 * (X - Q((0, h))[0]), .4); [f.stroke(P(*[(x, y + z) for x, y in L]), GOLD[2 if z < 3 else 3], .65, body, 60) for z in (0, 6.4)]
        for n in range(4): q = Q((-10 + 6.4 * n, h + 2.6 + (0, -.8, 1.4, 5)[n])); f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 1.7) & body, GOLD[3])
    # its beard: what has run down while it was talking
    j = p['jaw']; my = 46.6 - 2.6 * j; sc = min(1, max(.1, tall / 50)); alive = tall > 20
    for x, l, r_ in ((-9.4, 9, 2.3), (8.6, 11, 2.4), (-5.2, 15, 2.8), (4.6, 17, 2.8), (-.6, 21, 3.1)) if alive else ():
        l *= sc
        q = Q((x, my)); e = Q((x * .8, my - l)); e = (e[0] * .55 + (q[0] + p['late'] * .8) * .45, e[1] * .55 + (q[1] + l) * .45); drop([q, ((q[0] + e[0]) / 2, (q[1] + e[1]) / 2 - .4), e], (r_ + .8, r_, r_ * .9), .12, 0)
    # the mouth: it opens in threads
    M = [(-10.4, 48.6 - j), (-8, 51.4 + 1.6 * j), (-2, 52 + 2.4 * j), (4, 52 + 2.4 * j), (9.4, 51.4 + 1.6 * j), (11.4, 48.4 - j), (7, 46 - 3.4 * j), (0, 45.6 - 4 * j), (-6.4, 46 - 3.4 * j)]; m = ring(P(*M)) & alive; f.flat(m, PIT[0]); f.ink(m & grow(grow(~m)) & ~grow(~m), PIT, .7, 0); q = Q((1, 47)); f.glow(np.where(m, (.60 - np.hypot((X - q[0]) / 1.5, Y - q[1] - 1) / 9) * p['gut'], 0), FLAME)
    for x, k in ((-6, 1.), (-1.4, .7), (4, .9), (8, .6)): A, Z = Q((x, 52 + 2 * j)), Q((x + .6, 46.4 - 3.4 * j)); z = (A[0] + (Z[0] - A[0]) * k, A[1] + (Z[1] - A[1]) * k); m2 = tube([A, ((A[0] + z[0]) / 2, (A[1] + z[1]) / 2), z], (1.6, .85, 1.1), 16)[0] & m; f.ink(m2, WAX, .74, 0)
    # hollows for eyes, melted from inside; and heavy lids
    o, br = p['eyes'], p['brow']
    for x, n, w_ in ((-7.2, 1, 7.), (7.4, -1, 6.8)) if alive else ():
        m = ring(P((x - 6.4 * n, 63.6), (x - 2 * n, 66.4), (x + 4 * n, 64.8), (x + 6 * n, 60.4), (x + 3 * n, 56), (x - 3.4 * n, 54), (x - 7 * n, 57.6))); f.flat(m, PIT[0]); f.flat(m & grow(~m), PIT[1]); q = Q((x, 60.4)); f.eye(q[0], q[1], w_ - 1.6, 4.5, FLAME, o, n * (.14 + .40 * br) + rot * .9, PIT[0], look=p['look'], cut=m, k=.86); f.flat((np.hypot((X - q[0] - p['look'][0]) / 1.4, (Y - q[1] - p['look'][1] - .3) / 1.9) < 1) & (o > .3), PIT[0])
        wax(ring(P((x - 8 * n, 63 + br), (x - 3 * n, 69), (x + 4 * n, 68.4), (x + 8 * n, 64.6 - 2.6 * br), (x + 6.4 * n, 61.6 - 2.4 * br + 0), (x + 1 * n, 65.2 - 1.4 * br), (x - 5 * n, 64.4), (x - 8.4 * n, 59.4))), 3, .12 - .05 * (n < 0)); q = Q((x - 7 * n, 60)); drop([q, (q[0] - n * .4, q[1] + 3), (q[0], q[1] + 6.4)], (1.7, 1.4, 1.7), .10)
    if alive: q0, q1, q2 = P((.2, 63.4), (-1., 59), (-1.8, 55.4)); drop([q0, q1, q2], (1.8, 2.5, 3.3), .14)
    if not alive:                                                    # what is left of its face, at peace on what is left of it
        y = max(3.2, tall * .52)
        for u in (-9, 9): f.stroke([(x0 + u - 4.6, GROUND - y - .6), (x0 + u, GROUND - y + 1.2), (x0 + u + 4.6, GROUND - y - .6)], WAX[0], .8)
        f.stroke([(x0 - 3.4, GROUND - y + 2.4), (x0, GROUND - y + 3.4), (x0 + 3.4, GROUND - y + 2.4)], WAX[1], .7)
    f.stroke(P((-12, 34), (-12.4, 24), (-13, 14)), WAX[5], .8, body)
    if tall > 26: hair(1, p['hair'][1], -.08, 1.15); hair(-1, p['hair'][0], .08, .92)
    # the crater, its rim, and what overflows
    for x, l, r_ in ((-11.6, 7, 2.2), (12.2, 8, 2.3), (4.6, 5, 2.), (-3.4, 4, 1.9)) if alive else (): drop(P((x, 75), (x * 1.03, 75 - l * .5), (x * 1.02, 75 - l)), (2.4, r_ * .86, r_ * 1.12), .12)
    m = ring(P((-16, 76.6), (-9, 79), (0, 79.6), (10, 79), (16.8, 76.6), (10, 73.6), (1, 72.8), (-9, 73.6))); wax(m, 3, .20); m = ring(P((-12, 76.8), (0, 78.4), (12.6, 76.8), (0, 74.6))); f.flat(m, WARM[0]); g = p['fl']; f.glow(np.where(m, .50 + .4 * min(1, g) - np.hypot(X - top[0], Y - top[1]) / 34, 0) * (g > .12), FLAME)
    wk = Q((.4, 83)); f.stroke([top, wk], PIT[0], 1., np.ones((H, W), bool))
    if g > .1:                                                       # the flame is its mitre: two leaves, one behind the other
        fx, fy = Q((0, 78))[:2]; q = 1.4 * math.sin(tau * p['t'] * 3); bx, by = p['fb']; ln = 26 * math.sin(up) * .8 + bx; hot = np.maximum(tongue(fx - 3.4, fy + 1, (30 + 3 * q - by) * g, 8.4 * min(1.25, .55 + .45 * g), ln * g - 2.6, p['t'] * 3, 0), tongue(fx + 4.4, fy + 1, (25 - 3 * q - by) * g, 7.6 * min(1.25, .55 + .45 * g), ln * g + 3.6, p['t'] * 3 + .4, 0) * .95); f.glow(hot * ~m, FLAME)
    # new wax over the old: a hood that has no openings
    ct = p['coat']
    if ct > .03:
        h1 = 76 - 74 * ct; dr = [(-19.4, h1 + 8), (-17, h1 - 4), (-13.4, h1 - 5), (-11, h1 + 4), (-7.6, h1 - 1), (-4, h1 - 10), (-.6, h1 - 9), (2, h1 + 2), (5.4, h1 + 1), (8, h1 - 7), (11.4, h1 - 6), (14, h1 + 3), (17.6, h1 - 2), (20, h1 + 7)]
        m = ring([(x, min(GROUND, y)) for x, y in P((-13, 77), *[(-18.4, h) for h in np.linspace(74, h1 + 14, 4)], *dr, *[(19.4, h) for h in np.linspace(h1 + 14, 74, 4)], (14, 78), (0, 76))]) & ~ring(P((-12, 76.8), (0, 78.4), (12.6, 76.8), (0, 74.6))); wax(m, 12, .12)
        for x, n in ((-7.6, 1), (8.2, -1)):
            if h1 < 54: f.stroke(P((x - 5 * n, 60.6), (x, 58.4), (x + 5 * n, 60)), WAX[2], .8, m); f.stroke(P((x - 5 * n, 62), (x, 60), (x + 5 * n, 61.6)), WAX[5], .6, m)
        for x, h0, l in ((-11, 70, 22), (-3, 52, 26), (4, 66, 30), (12, 60, 28)): f.stroke(P((x, h0), (x + .5, max(h1 + 6, h0 - l))), WAX[5], .7, m); f.stroke(P((x + 2, h0 - 2), (x + 2.4, max(h1 + 4, h0 - l))), WAX[2], .6, m)
    cup(-27, 0, 0); f.p = p; f.Q = Q; f.top = top; f.up = up; return f
def nod(s, up=0.): return ((0., 0.), (-1. + 4.5 * s, -26. + .6 * s - up * .3), (1. + 3. * s, -52. + 4. * s - up * .7), (0. - 15. * s, -76. + 12. * s - up))
def drops(f, L):                                                     # boiling wax in the air, long in the direction it goes
    for x, y, vx, vy, r in L: x, y = CX + x, min(GROUND - 1.4, GROUND + y); m = tube([(x, y), (x - vx * .5, y - vy * .5), (x - vx, y - vy)], (r, r * .7, .5), 14)[0]; f.part(m, WARM, .56 + .4 * (Y < y) - .1 * (X > x))
def smoke(f, k, n=6, r=1.):                                          # the thread that a wick leaves
    x, y = f.top[0] - CX, f.top[1] - GROUND; f.smoke([(CX + x + (1.2 + 1.1 * j) * math.sin(j * 1.1 - k * .9), GROUND + y - 7 - 6.2 * j - 1.5 * k, (1.3 + .55 * j) * r * (1 if j < 9 else 0), .95) for j in range(n)], SOOT, seed=2)
def idle(i):
    t, b, l, l2, l3 = sway(i); s = {7: .10, 8: .24, 9: .40, 10: .56, 11: .70, 12: .82, 13: .92, 14: 1., 15: 1.06, 16: .55, 17: -.16, 18: -.22, 19: -.10}.get(i, 0.); o = {3: .4, 4: .06, 5: .45, 9: .62, 10: .5, 11: .38, 12: .28, 13: .18, 14: .08, 15: .05, 16: .8, 17: 1.1, 18: 1.05, 19: .9}.get(i, .74)      # it drops off in the middle of a sentence
    return figure(sp=nod(s, 1.1 * b + (3 if i in (17, 18) else 0)), wd=1.2 - .012 * b, fl=1 + .06 * l - .28 * max(0, s), fb=(1.5 * l2 + {15: -3, 16: 6, 17: 9, 18: -3}.get(i, 0), 0.), eyes=o, jaw=.40 + .12 * l2 + (.7 if i in (17, 18) else 0), brow=.5 - .3 * max(0, s) - (.5 if i in (17, 18) else 0), hair=(.8 * l2 + {15: -3., 16: 6., 17: 5., 18: -3., 19: -1.}.get(i, 0), .8 * l3 + {15: -3., 16: 5., 17: 6., 18: -2., 19: -2.}.get(i, 0)), t=t, late=.7 * l3)
ZERO = idle(0).p
AT = steps(ZERO, None, dict(sp=((0, 0), (1, -25), (6, -50), (11, -72)), brow=.9, fl=.8, hair=(2, 2), fb=(4, 0), t=.1), dict(sp=((0, 0), (5, -23), (17, -44), (33, -58)), wd=1.24, brow=1.1, eyes=.6, fl=.62, jaw=.2, hair=(3, 3), fb=(7, 0), t=.2), dict(sp=((0, 0), (8, -18), (25, -35), (45, -43)), wd=1.30, eyes=.45, fl=.5, jaw=.1, brow=1.3, hair=(1, 1), fb=(4, 0), t=.3), dict(x=-10, sp=((0, 0), (-3, -31), (-14, -62), (-36, -86)), wd=1.08, eyes=1.05, fl=1.15, jaw=1., brow=.9, hair=(12, 14), fb=(22, 0), late=4., t=.4, pud=.92), dict(x=-18, sp=((0, 0), (-9, -29), (-28, -52), (-56, -58)), wd=1.20, eyes=.85, fl=.5, jaw=1.4, brow=1.3, hair=(-3, -5), fb=(-13, 9), late=-3., t=.5, pud=1.05), dict(sp=((0, 0), (-9, -27), (-29, -49), (-57, -53)), wd=1.22, fl=.42, jaw=1.1, hair=(3, 3), late=1., t=.6), dict(x=-13, sp=((0, 0), (0, -26), (-7, -51), (-26, -63)), fl=.35, jaw=.5, eyes=.6, brow=.5, hair=(2, 2), fb=(-6, 0), t=.7, late=0.), dict(x=-6, sp=((0, 0), (2, -26), (5, -53), (9, -78)), wd=1.17, fl=.7, jaw=.4, eyes=.9, hair=(-5, -5), fb=(-7, 0), t=.8, pud=1.), dict(x=-1, sp=((0, 0), (0, -26), (2, -52), (3, -75)), wd=1.2, fl=.9, eyes=.74, hair=(1, 1), fb=(2, 0), t=.9))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); x, y = f.top
    if i == 4: drops(f, [(-22 + 13 * n, -104 + 5 * (n % 2) + 3 * n * n, -7, 1.5 + 2.5 * n, 2.6 - .2 * n) for n in range(4)])
    if i in (5, 6):                                                    # it empties its crater at her
        k = i - 5; h = np.maximum(jet(x + 2, y + 2, math.pi - .16, 82 - 16 * k, 21 - 6 * k, .3 + .3 * k, 0, 1.2 - .2 * k, .30), jet(x + 2, y + 2, math.pi - .34, 54 - 12 * k, 13 - 4 * k, .7 + .3 * k, 0, 1.1 - .2 * k)); f.glow(h * ~f.solid * (Y < GROUND), FLAME)
        drops(f, [(x - CX - 14 - 11 * n - 6 * k, y - GROUND + 22 + 5. * n * (.55 + .7 * k) + 3 * (n % 2), -5, 4 + n, 2.5 - .2 * (n % 3)) for n in range(6)]); sparks(f, [(x - 20 - (n * 17) % 62, y - 16 - (n * 11) % 20 - 7 * k, 1.1) for n in range(6)], FLAME)
        if k: dust(f, CX - 112, GROUND - 1, 6, 22, .6, 4)
    if i == 7: smoke(f, 0, 4, .8); drops(f, [(x - CX - 8, y - GROUND + 14, 0, 5, 2.2), (x - CX - 3, y - GROUND + 25, 0, 4, 1.8)])
    return f
CT = steps(ZERO, None, dict(sp=nod(-.1, 3), fl=1.2, eyes=.9, brow=.1, t=.1), dict(sp=nod(-.05, 6), wd=1.16, fl=1.42, eyes=.8, jaw=.7, brow=-.2, t=.2), dict(sp=nod(0., 4), wd=1.2, fl=1.3, coat=.14, eyes=.5, t=.3, jaw=.4), dict(sp=nod(0., 1), wd=1.24, fl=1.12, coat=.44, eyes=.2, t=.4, hair=(-1, 1)), dict(sp=nod(0., -2), wd=1.28, fl=1., coat=.76, eyes=.05, t=.5, pud=1.05), dict(sp=nod(0., -3), wd=1.31, coat=.97, t=.58, pud=1.1, hair=(-1.5, 1.5)), dict(sp=nod(.03, -2.6), t=.66, fl=1.05), dict(sp=nod(0., -2), t=.74, fl=.98), dict(sp=nod(0., 1), wd=1.25, coat=.55, t=.82, eyes=.3, pud=1.08), dict(sp=nod(-.04, 2), wd=1.21, coat=.10, t=.91, eyes=.7, brow=.4, pud=1.03, hair=(0, 0)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the light goes through the new wax, and rises from it
        k = i - 4; e = f.solid & ~grow(grow(~f.solid)) ; q = grow(grow(grow(f.solid))) & ~grow(f.solid) & (Y < GROUND - 6) & (np.abs(X - CX) < 36); f.glow(np.where(q & (noise(X * .16 + i, Y * .12 + i * .6, 5) > .40), .62 - .06 * abs(k - 2), 0), FLAME)
        sparks(f, [(CX + (31 + 4 * (n % 3)) * (1 if n % 2 else -1), GROUND - 10 - (n * 19 + i * 9) % 78, 1.2 if n % 3 else .8) for n in range(10)], FLAME)
    return f
HT = steps(ZERO, dict(x=3, sp=((0, 0), (5, -24), (15, -47), (32, -64)), wd=1.17, fl=.6, fb=(-14, 0), eyes=.2, brow=-.5, jaw=1.2, hair=(-7, -6), late=-3., t=.1), dict(x=5, sp=((0, 0), (7, -24), (20, -46), (39, -60)), fl=.45, fb=(-18, 0), eyes=.14, hair=(-10, -9), late=-4., t=.2), dict(x=5, sp=((0, 0), (0, -23), (3, -45), (15, -64)), wd=1.24, fl=.7, fb=(8, 0), eyes=.5, jaw=.7, hair=(5, 5), late=2., t=.35), dict(x=3, sp=((0, 0), (-3, -26), (-6, -52), (-11, -74)), wd=1.2, fl=.8, fb=(5, 0), eyes=.9, brow=1.1, hair=(4, 4), late=1., t=.5), dict(x=1, sp=((0, 0), (0, -26), (3, -52), (4, -77)), fl=.95, fb=(-4, 0), eyes=.85, brow=.9, jaw=.5, hair=(-3, -3), late=-1., t=.7), dict(x=0, sp=nod(.02, 0), fl=1., fb=(1, 0), eyes=.74, brow=.7, hair=(1, 1), late=0., t=.9), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); x, y = f.top[0] - CX, f.top[1] - GROUND
    if i < 3: drops(f, [(x - 10 - 9 * n - 6 * i, y - 8 + 6 * n * n * .5 + 9 * i, -4, 2 + 2 * n, 2.4 - .3 * n) for n in range(3)])
    return f
low = lambda h, d=0.: ((0., 0.), (d * .2, -h * .34), (d * .6, -h * .68), (d, -h))
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(x=4, sp=((0, 0), (0, -26), (2, -53), (0, -79)), wd=1.2, fl=1.55, fb=(0, 0), eyes=1.1, brow=-.7, jaw=1.1, hair=(3, 3), late=0., t=.3), dict(sp=low(70, -4), wd=1.26, fl=1.6, hair=(0, 0), pud=1.06, t=.4), dict(sp=low(58, -7), wd=1.32, fl=1.45, eyes=.9, pud=1.13, t=.5), dict(sp=low(46, -4), wd=1.40, fl=1.3, eyes=.7, brow=-.9, pud=1.2, t=.6, jaw=.8), dict(sp=low(34, 0), wd=1.5, fl=1.1, eyes=.5, pud=1.26, t=.7), dict(sp=low(25, 2), wd=1.6, fl=.85, eyes=.34, pud=1.32, t=.8, jaw=.4), dict(sp=low(18, 2), wd=1.68, fl=.6, eyes=.2, pud=1.37, t=.9, cups=.7, jaw=.2), dict(sp=low(13, 1), wd=1.72, fl=.36, eyes=.1, pud=1.4, t=1., cups=.4), dict(sp=low(12, 0), fl=0., gut=0., eyes=.05, pud=1.42, cups=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 10: smoke(f, i - 10, 8, 1 - .10 * (i - 10))
    if i == 10: sparks(f, [(f.top[0], f.top[1] - 4, 1.2)], FLAME)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'candle', FLAME, WAX
