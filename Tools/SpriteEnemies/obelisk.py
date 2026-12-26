"""Obelisco del Vacío: nobody carved it. The writing was there when they dug it up, and it was about them."""
import kit; CANVAS = kit.BIG; kit.canvas(*CANVAS)
from kit import *
STONE = ramp('06060e', '12122a', '222248', '38386e', '5a5aa0', '9a9ae0'); RUNE_ = ramp('0c3a4a', '1a8aa0', '4ae0e0', 'c8ffff', 'ffffff'); VOIDC = ramp('2a0c4a', '6a1fb0', 'c05aff', 'f0c0ff', 'ffffff')
PALETTE = STONE
#  y: how high it floats. sh: the four stones that turn round it (angle, distance). eye: the slit in the middle
BASE = dict(x=0, y=10, r=0., rune=.55, eye=.6, orb=0., R=1., open=0., t=0., beam=0., sq=1., look=0., parts=None)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); sq = p['sq']; R = lambda a, b: (ox + a * c - (b + 50) * s * sq, oy - 50 + a * s + (b + 50) * c * sq); t = p['t']; op = p['open']
    def stone(k, back):
        a = p['orb'] * tau + k * tau / 4; z = math.sin(a)
        if (z < 0) != back: return
        x, y = ox + math.cos(a) * 47 * p['R'], oy - 52 + z * 13 * p['R'] - 7 * math.cos(a * 2 + k); u = .8 + .22 * z; h = 13 * u; w = 6 * u; b = .25 * math.cos(a) ; P = lambda i, j: (x + i * math.cos(b) - j * math.sin(b), y + i * math.sin(b) + j * math.cos(b)); f.part(poly([P(0, -h), P(w, -h * .5), P(w * .8, h * .7), P(0, h), P(-w * .8, h * .7), P(-w, -h * .5)]), STONE, .52 + .14 * z - (X - x) * .035, .4); f.ink(poly([P(0, -h), P(w, -h * .5), P(w * .8, h * .7), P(0, h)]), STONE, .34 + .12 * z, .4); q1 = np.abs((X - x) * math.cos(b) + (Y - y) * math.sin(b) + w * .4) < .6; f.glow(np.where(poly([P(-w * .7, -h * .4), P(0, -h * .5), P(0, h * .5), P(-w * .6, h * .5)]) & (np.abs((Y - y + k) % 4 - 2) < 1) & (np.abs(X - x + w * .4) < 1.4), p['rune'] * (.8 if not back else .5), 0), RUNE_)
    for k in range(4): stone(k, True)
    # the needle: two faces and a point, in blocks that can come apart
    N = ((0, 24), (24, 50), (50, 76), (76, 100)); off = p['parts'] or [(0, 0, 0)] * 4
    for k, (a, b) in enumerate(N):
        dx, dy, dr = off[k]; dy += -op * (k - 1.2) * 5; cc, ss = math.cos(dr), math.sin(dr); mid = -(a + b) / 2
        def P(u, v): v0 = v - mid; return R(dx + u * cc - v0 * ss, dy + mid + u * ss + v0 * cc)
        wa, wb = 17 - a * .075, 17 - b * .075; L = [P(-wa, -a), P(-wb, -b), P(2, -b - (0)), P(2, -a + 2)]; Rr = [P(2, -a + 2), P(2, -b), P(wb, -b - 0), P(wa, -a - 1)]
        if k == 3: L = [P(-wa, -76), P(-wa * .94, -96), P(1, -116), P(2, -74)]; Rr = [P(2, -74), P(1, -116), P(wa * .94, -97), P(wa, -77)]
        lm, rm = poly(L), poly(Rr); f.part(lm | rm, STONE, .3); f.ink(lm, STONE, .56 - .002 * (Y - P(0, -b)[1]) + .13 * (noise(X * .16, Y * .30, 4 + k) - .5), .5); f.ink(rm, STONE, .30 + .12 * (noise(X * .16, Y * .30, 9 + k) - .5), .5); tm = tube([P(2, -a + 2), P(2, -b if k < 3 else -116)], (.7, .7), 24)[0]; f.ink(tm & (lm | rm), STONE, np.full((H, W), .84), .2)
        if k == 3: tm = tube([P(-wa * .94, -96), P(2, -94), P(wa * .94, -97)], (.7, .7, .7), 24)[0]; f.ink(tm & (lm | rm), STONE, np.full((H, W), .78), .2)
        # its writing, read upwards
        for j in range(3):
            for i in range(2):
                v = a + 5 + j * 7.6
                if v > b - 3 or (32 < v < 68): continue
                z = P(-12 + i * 7.4, -v); u, w = X - z[0], Y - z[1]; h = (k * 7 + j * 3 + i * 5) % 6; g = ((np.abs(u) < .7) & (np.abs(w) < 2.6)) if h in (0, 3, 4) else np.zeros((H, W), bool); g |= ((np.abs(w + 2) < .7) & (np.abs(u) < 2.2)) if h in (1, 3, 5) else np.zeros((H, W), bool); g |= ((np.abs(w - 2) < .7) & (np.abs(u) < 2.2)) if h in (1, 2, 4) else np.zeros((H, W), bool); g |= (np.abs(np.hypot(u, w) - 1.9) < .6) if h in (2, 5) else np.zeros((H, W), bool)
                f.glow(np.where(g & lm, np.clip(p['rune'] * (.7 + .5 * math.sin(tau * t * 2 - v * .12)), .12, 1.1), 0), RUNE_)
    if op > .05:                                                # what holds the blocks together
        for k in range(3): z = R(0, -(24, 50, 76)[k] - op * (k - .7) * 5); f.glow(np.where((np.abs(Y - z[1]) < 1.2 + 2.4 * op) & (np.abs(X - z[0]) < 13) & ~f.solid, .6 + .5 * op, 0), VOIDC)
    # the eye
    e = p['eye']; z = R(0, -50 - 0); u, w = (X - z[0]) * c + (Y - z[1]) * s, -(X - z[0]) * s + (Y - z[1]) * c; hs_ = 15.; prof = np.sqrt(np.clip(1 - (w / hs_) ** 2, 0, 1)) * 8.4 * max(.08, e); m = (np.abs(u) < prof) & (np.abs(w) < hs_); f.part(grow(m), STONE, .12); f.flat(m, STONE[0]); d = np.hypot(u - p['look'], w); f.glow(np.where(m, np.clip(1.15 - d / (3.6 + 5 * e), .28, 1.05), 0), VOIDC); f.light[m & (np.abs(u - p['look']) < 1.1) & (np.abs(w) < 7.5 * e)] = STONE[0]
    for k in range(4): stone(k, False)
    d = ((X - ox) / (24 - p['y'] * .4)) ** 2 + ((Y - GROUND + .5) / 2.6) ** 2; f.glow(np.where((d < 1) & ~f.solid & CHECK, .32 * p['rune'], 0), RUNE_)
    if p['beam'] > 0:
        x1, y1 = CX - 140, GROUND - 26; x0, y0 = z[0] - 6, z[1]; L = math.hypot(x1 - x0, y1 - y0); a = ((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / L; b = np.abs(-(X - x0) * (y1 - y0) + (Y - y0) * (x1 - x0)) / L; w = (2 + 5.4 * p['beam']) * (.8 + .3 * np.sin(a * .3 - t * 60)); f.glow(np.where((a > 0) & (a < L) & (b < w), (1.15 - b / w * .8) * min(1, p['beam'] + .2), 0), VOIDC)
    f.p = p; f.z = z; return f
def idle(i): t, b, l, l2, l3 = sway(i); return figure(t=t, y=10 + 3 * b, r=.018 * l2, orb=t / 4, rune=.52 + .16 * l3, eye={15: .3, 16: .06, 17: .3}.get(i, .60 + .06 * l), look=-1.6 + 1.4 * l3)
AT = steps(BASE, None, dict(y=12, eye=.3, rune=.8, orb=.05, look=0), dict(y=15, eye=.1, rune=1.1, R=.8, orb=.14), dict(y=17, eye=.05, rune=1.3, R=.6, orb=.26, sq=.98), dict(y=14, x=4, eye=1.2, beam=.4, R=1.1, orb=.36, sq=1.02, look=-2), dict(x=7, beam=1., eye=1.35, r=.04, orb=.42, R=1.2), dict(x=7, beam=.8, r=.045, orb=.47), dict(x=5, beam=.3, eye=1., rune=.9, orb=.51, R=1.1, r=.02), dict(x=2, beam=0., y=12, eye=.75, rune=.7, r=0., orb=.51, R=1.), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12)
    if 2 <= i <= 3: z = f.z; sparks(f, [(z[0] + math.cos(k * 1.05 + i) * (30 - 9 * (i - 2)), z[1] + math.sin(k * 1.05 + i) * (30 - 9 * (i - 2)), 1.2) for k in range(6)], VOIDC)
    if i in (5, 6): f.glow(blast(CX - 134, GROUND - 28, (18, 24)[i - 5], (1.2, .7)[i - 5], i), VOIDC)
    return f
#  it lets itself fall
HV = steps(BASE, None, dict(y=16, R=.9, eye=.4, orb=.03), dict(y=26, R=.8, eye=.7, rune=.9, orb=.08, x=-14), dict(y=35, x=-44, r=-.05, orb=.12, rune=1.1), dict(y=39, x=-74, r=0., look=0, orb=.15), dict(y=38, x=-82, eye=1.2), dict(y=0, x=-84, R=1.4, sq=.97, eye=1.3, rune=1.3, orb=.17), dict(y=0, sq=1.01, R=1.5, orb=.18), dict(y=1, sq=1., R=1.3, rune=1., orb=.19), dict(y=12, x=-58, r=.05, R=1.1, eye=.8, orb=.21), dict(y=13, x=-20, r=.03, R=1., eye=.6, rune=.7, orb=.24), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    f = figure(HV[i], t=i / 12)
    if 6 <= i <= 9: k = i - 6; dust(f, CX - 84, GROUND + 1, 13, (30, 46, 56, 62)[k], (1.2, 1., .6, .25)[k], 3, None, .3); f.glow(np.where((np.abs(np.hypot(X - CX + 84, (Y - GROUND) * 4) - 26 - 22 * k) < 2.6) & (Y < GROUND + 2) & ~f.solid, .95 - .24 * k, 0), VOIDC)
    return f
CT = steps(BASE, None, dict(open=.2, rune=.7, R=1.05, orb=.02), dict(open=.6, rune=.9, eye=.9, R=1.15, orb=.05), dict(open=1.1, rune=1.1, eye=1.1, R=1.25, y=13, orb=.10), dict(open=1.5, rune=1.3, eye=1.3, R=1.35, y=14, orb=.17), dict(open=1.7, orb=.26), dict(open=1.7, orb=.36), dict(open=1.5, orb=.46, rune=1.2), dict(open=1., orb=.55, R=1.2, eye=1.), dict(open=.5, orb=.62, R=1.1, rune=.9, y=12), dict(open=.15, orb=.67, R=1., rune=.7, eye=.7), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(CT[i], t=i / 12)
    if 3 <= i <= 8:
        for q in range(3): r = 74 - ((q / 3 + i * .19) % 1) * 60; d = np.hypot(X - CX, (Y - GROUND + 64)); an = np.arctan2(Y - GROUND + 64, X - CX); f.glow(np.where((np.abs(d - r) < 1.1) & (np.abs((an * 9 / tau + q * .3) % 1 - .5) < .3) & ~f.solid, 1. - r / 90, 0), VOIDC)
    return f
HT = steps(BASE, dict(x=6, r=.10, eye=.15, rune=1.2, R=1.3, open=.5, orb=.01), dict(x=13, r=.18, eye=.1, rune=1.4, R=1.5, open=.8, orb=.02), dict(x=11, r=.09, eye=.4, rune=1., R=1.3, open=.4, orb=.02), dict(x=6, r=-.03, eye=.6, rune=.7, R=1.1, open=.1, orb=.01), dict(x=3, r=-.03, R=1.05, open=0., orb=.0), dict(x=1, r=0., R=1., rune=.55), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12)
def death(i):
    if i < 2: return hurt(i)
    k = i - 2; fall = [(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)]; q = max(0, k - 2)
    if q > 0: g = lambda d, y0, r0, v: (d * min(1, q / 5), min(y0, 1.1 * q * q * v), r0 * min(1, q / 5)); fall = [(0, 0, 0), g(24, 24, .5, 1.6), g(-30, 50, -1.35, 2.1), g(20, 80, 1.9, 2.6)]
    f = figure(BASE, x=9, y=max(0, 12 - max(0, k - 1) * 5), r=(.05, -.03, .02, 0)[min(k, 3)], eye=(1.4, 1.5, .8, .3)[k] if k < 4 else .0, rune=max(.0, (1.5, 1.7, 1.4, 1., .8, .55, .4, .28, .18, .1)[min(k, 9)]), R=1 + .1 * k if k < 4 else 1.4, open=(1.2, 1.8, 1.2, .3)[k] if k < 4 else 0, orb=.03 * min(k, 4), parts=fall, t=i / 12)
    if k == 2: f.glow(blast(CX + 9, GROUND - 60, 40, 1., 3) * ~f.solid, VOIDC)
    if 5 <= k <= 8: dust(f, CX + 6, GROUND + 1, 13, 26 + 9 * (k - 5), (1.1, .9, .6, .3)[k - 5], 4, None, .3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[6])
