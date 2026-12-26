"""Medusa de Cloaca: it floats, it drinks the lightning of the pipes and there is a skull inside its bell."""
from kit import *
BELL = ramp('0f1734', '1d2f63', '2f5796', '4a8bc0', '7cc4de', 'b9ecec', 'ecfffb'); FLESH = ramp('2b1440', '55256b', '8d3f93', 'c86bb0', 'f2a6cc'); BONEB = ramp('243763', '4d79a5', '8fc0cf', 'd4f1e4', 'ffffff')
PALETTE = BELL + FLESH + BONEB
#        x on the rim (-1..1), length, width: far ones first
TENT = [(-.62, 38, 1.7, 0), (.30, 41, 1.7, 0), (.82, 35, 1.6, 0), (-.86, 41, 2.1, 1), (-.16, 45, 2.2, 1), (.58, 40, 2.1, 1)]
BASE = dict(x=0, y=0, bw=21., bh=19., tilt=0., open=1., t=0., sway=3.2, reach=None, spread=1., limp=0., eyes=1., charge=0., skull=1., inner=1., curl=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx = CX + p['x']; by = GROUND - 45 - p['y']; bw, bh, tl = p['bw'], p['bh'], p['tilt']; t = p['t']
    rim = lambda u, d=0.: (bx + u * bw * .94 + d * tl * 6, by + tl * u * 7 + d + (1 - u * u) * 2.6)
    def tent(i):
        u, L, w, near = TENT[i]; a = rim(u, 1.); n = 7; P = [a]; r = p['reach'][i] if p['reach'] and p['reach'][i] else None
        if r: P += [(a[0] + x, a[1] + y) for x, y in r]
        else:
            for k in range(1, n):
                q = k / (n - 1); s = math.sin(tau * (t - q * .55 + i * .17)) * p['sway'] * q * (1.5 - .5 * q); P.append((a[0] + u * 6 * q * p['spread'] + s - p['tilt'] * 8 * q + p['curl'] * 6 * math.sin(q * 3), min(GROUND + 2 - (i % 3) * .7, a[1] + L * q * (1 - p['limp'] * .5))))
        m, v, q, _ = tube(P, (w * 1.25, w, w * .8, w * .55), 56); beads = np.abs((q * 9 + i * .3) % 1 - .5) < .16
        f.part(m, FLESH if near else FLESH[:4], v + (.02 if near else -.22) + .22 * beads); f.norim |= m
        if p['charge'] > 0:
            z = np.abs((q * 2.4 - t * 6 + i * .37) % 1 - .5) / (.10 + .24 * p['charge']); f.glow(np.where(m, (1 - z) * (.55 + .5 * p['charge']), 0), VOLT)
    for i in (0, 1, 2): tent(i)
    # the frilled arms of its mouth
    for i, (u, L) in enumerate(((-.3, 25), (.12, 29), (.42, 22))):
        a = rim(u, 0); P = [a] + [(a[0] + math.sin(tau * (t - q * .4 + i * .3)) * 2.6 * q - p['tilt'] * 7 * q, min(GROUND + 1, a[1] + L * q * p['open'] * (1 - p['limp'] * .5))) for q in (.33, .66, 1)]
        m, v, q, d = tube(P, (3.6, 4.4, 3.4, 1.2), 40); f.part(m, FLESH, v * .8 + .1 * np.sin(q * 34 + d * 3))
    for i in (3, 4, 5): tent(i)
    # the bell: it is glass, so its edge is bright and its middle is dark; the lip hangs in scallops
    dx, dy = X - bx, Y - by - tl * (X - bx) / max(bw, 1) * 7; u = dx / bw; top = -bh * np.sqrt(np.clip(1 - np.abs(u) ** 2.3, 0, 1)); lip = (1 - u * u) * 2.6 + 2.2 + 1.7 * np.abs(np.sin(u * 7.2 + .6))
    bell = (np.abs(u) < 1) & (dy > top) & (dy < lip); r = np.sqrt(np.clip(u ** 2 + np.where(dy < 0, dy / bh, dy / 12) ** 2, 0, 1)); nz = np.sqrt(np.clip(1 - r * r, 0, 1))
    v = .10 + .46 * r ** 3.2 + .20 * np.clip(u * LX + dy / bh * LY, 0, 1) + .1 * (dy > lip - 3); ribs = np.abs(np.sin(np.arcsin(np.clip(u / np.sqrt(np.clip(1 - np.clip(dy / bh, -1, 0) ** 2, .02, 1)), -1, 1)) * 4)) < .13; f.part(bell, BELL, v + .07 * ribs)
    if p['skull'] > 0:                                          # whoever came down to clean the pipes
        cx, cy = bx - 2.4, by - bh * .44; m, sv, nx, ny = ball(cx, cy, 8.2, 7.4); jaw = (np.abs(X - cx + 1.2) < 4.6) & (Y > cy + 3) & (Y < cy + 9.6); m |= jaw; sv = np.where(jaw, .5 - (X - cx) * .05, sv); f.ink(m & bell, BONEB, sv * .84 - .03, .35)
        teeth = jaw & (Y > cy + 6) & ((np.abs((X - cx) % 2.4 - 1.2) < .55) | (np.abs(Y - cy - 6.6) < .6)); f.flat(teeth & bell, BELL[0]); f.flat((np.abs(X - cx + 1.9) + np.abs(Y - cy - 3.4) < 1.5) & bell, BELL[0])
        for ex, w in ((-4.3, 2.3), (1.7, 2.7)):
            e = ((X - cx - ex) / w) ** 2 + ((Y - cy - .2) / 2.7) ** 2 < 1; f.flat(e & bell, BELL[0])
            if p['eyes'] > 0: f.glow(np.where(e & bell, p['eyes'] * (1.12 - np.hypot(X - cx - ex + .5, Y - cy - .4) / 2.6), 0), VOLT)
    gl = bell & (np.abs(np.hypot(u + .06, dy / bh + .04) - .80) < .055) & (u < -.22) & (u > -.74) & (dy < -2); f.ink(gl, BELL, np.full((H, W), .97), 0); f.ink(bell & (np.hypot(dx - bw * .36, dy + bh * .66) < 1.5), BELL, np.full((H, W), .9), 0)
    f.top = by - bh; f.at = (bx, by); f.p = p; return f
TEST = [{}, dict(bw=17, bh=23, y=6, t=.3, spread=-.6, charge=.3), dict(x=-6, y=2, tilt=-.35, bw=24, bh=16, t=.6, charge=1., reach=[None, None, None, [(-16, 4), (-34, 0), (-50, 6)], [(-10, 14), (-30, 14), (-46, 18)], None])]
del TEST
def idle(i):
    t = i / 24; b = math.sin(tau * t); l = math.sin(tau * (t - .18)); f = figure(t=t, y=2.6 * math.sin(tau * (t - .30)), bw=21 + 1.8 * b, bh=19 - 1.7 * b, spread=1 + .5 * l, open=1 - .10 * l, tilt=.05 * math.sin(tau * (t - .1)), eyes=1. if i not in (16, 17) else .35)
    if i in (7, 8): f.glow(bolt((f.at[0] - 14, f.at[1] + 12), (f.at[0] - 5, f.at[1] + 24), 40 + i, 3, .8, 0) * .8, VOLT)
    if i in (19, 20): f.glow(bolt((f.at[0] + 7, f.at[1] + 10), (f.at[0] + 15, f.at[1] + 26), 50 + i, 3, .8, 0) * .8, VOLT)
    return f
N = None
def attack(i):
    P = [None, dict(t=.05, x=2, y=3, bw=19, bh=21.5, spread=.2, charge=.15), dict(t=.12, x=6, y=7, bw=17, bh=24, tilt=.22, spread=-.4, charge=.35, curl=1.),
      dict(t=.2, x=4, y=9, bw=18, bh=22, tilt=.36, charge=.6, reach=[[(8, 6), (18, 4), (27, -4)], N, N, [(4, 14), (16, 20), (30, 17)], [(8, 14), (22, 18), (35, 8)], N]),
      dict(t=.27, x=-10, y=2, bw=25, bh=15.5, tilt=-.38, charge=1., eyes=1.25, reach=[[(-14, -4), (-34, -10), (-52, -4)], N, N, [(-16, 5), (-36, 3), (-57, 10)], [(-14, 16), (-32, 19), (-50, 24)], N]),
      dict(t=.33, x=-11, y=0, bw=25.5, bh=15, tilt=-.34, charge=1., eyes=1.25, reach=[[(-13, 0), (-32, -2), (-49, 6)], N, N, [(-16, 9), (-36, 10), (-55, 19)], [(-13, 19), (-30, 25), (-46, 33)], N]),
      dict(t=.40, x=-7, y=-2, bw=23.5, bh=16.5, tilt=-.18, charge=.5, reach=[[(-9, 8), (-22, 15), (-32, 27)], N, N, [(-11, 14), (-24, 24), (-33, 36)], [(-6, 19), (-14, 32), (-20, 42)], N]),
      dict(t=.6, x=-3, y=-2, bw=21, bh=18.5, tilt=-.05, spread=1.5, charge=.2), dict(t=.82, x=-1, y=-2, bw=20, bh=20, spread=1.1)]
    if i in (0, 9): return idle(0)
    f = figure(**P[i]); x, y = f.at
    if i == 4: f.glow(np.maximum(bolt((x - 60, y + 8), (x - 88, y + 2), 3, 6, 1.6, 3), np.maximum(bolt((x - 54, y + 20), (x - 86, y + 14), 9, 6, 1.3, 2), bolt((x - 54, y - 6), (x - 84, y - 14), 5, 6, 1.1, 2))), VOLT)
    if i == 5: f.glow(np.maximum(bolt((x - 58, y + 16), (x - 85, y + 6), 13, 7, 1.5, 3), bolt((x - 50, y + 28), (x - 80, y + 22), 19, 7, 1.2, 3)), VOLT); sparks(f, [(x - 80, y - 8, 1.2), (x - 70, y - 14, .8), (x - 72, y + 34, 1.2)], VOLT)
    if i == 6: sparks(f, [(x - 72, y + 2, 1.2), (x - 80, y + 18, .8), (x - 60, y + 40, 1.2), (x - 66, y - 10, .7)], VOLT)
    return f
def hurt(i):
    P = [dict(t=.1, x=6, y=3, bw=24, bh=14.5, tilt=.30, spread=2.4, eyes=.2, sway=5), dict(t=.2, x=11, y=6, bw=26, bh=12.5, tilt=.42, spread=3.2, eyes=.1, sway=6), dict(t=.32, x=11, y=5, bw=20, bh=20, tilt=.26, spread=2, eyes=.3, sway=5), dict(t=.45, x=7, y=1, bw=18, bh=23, tilt=.05, spread=.2, eyes=.6), dict(t=.62, x=3, y=-2, bw=20, bh=20.5, tilt=-.07, spread=.5), dict(t=.82, x=1, y=-2, bw=21.5, bh=18.6, spread=.8)]
    if i == 6: return idle(0)
    f = figure(**P[i])
    if i in (1, 2, 3): sparks(f, [(f.at[0] - 26 - 3 * i, f.at[1] - 6 + 8 * i, 1.2), (f.at[0] - 20 - 4 * i, f.at[1] - 18 + 3 * i, .8), (f.at[0] - 30 - 2 * i, f.at[1] + 10 * i - 14, .7)], VOLT)
    return f
def cast(i):                                                    # it swallows the current and lets it out in every direction
    P = [None, dict(t=.06, y=1, bw=19.5, bh=21, charge=.15, spread=.5), dict(t=.12, y=5, bw=17.5, bh=23.5, charge=.35, spread=-.2), dict(t=.2, y=9, bw=16, bh=25.5, charge=.55, spread=-.7, curl=.6, eyes=1.1), dict(t=.28, y=11, bw=15.5, bh=26, charge=.7, spread=-.9, curl=1., eyes=1.2),
      dict(t=.35, y=6, bw=24, bh=17, charge=1., spread=3, eyes=1.3), dict(t=.42, y=5, bw=27, bh=14.5, charge=1., spread=4.4, eyes=1.35), dict(t=.5, y=5, bw=26.5, bh=15, charge=1., spread=4.2, eyes=1.3), dict(t=.58, y=4, bw=25, bh=16, charge=.7, spread=3.2, eyes=1.2), dict(t=.70, y=2, bw=22.5, bh=17.6, charge=.4, spread=2.), dict(t=.85, y=-1, bw=21, bh=19, charge=.15, spread=1.3)]
    if i in (0, 11): return idle(0)
    f = figure(**P[i]); x, y = f.at
    if i in (3, 4): sparks(f, [(x + math.cos(a) * r, y - 6 + math.sin(a) * r * .8, 1.2) for a, r in ((.4, 38 - 7 * i), (2.1, 42 - 7 * i), (3.6, 40 - 7 * i), (5.2, 44 - 7 * i))], VOLT)
    if i in (5, 6, 7, 8):
        hot = np.zeros((H, W)); R = {5: 30, 6: 42, 7: 47, 8: 46}[i]
        for k in range({5: 5, 6: 7, 7: 6, 8: 3}[i]): a = tau * k / 7 + .35 * i; hot = np.maximum(hot, bolt((x + math.cos(a) * 18, y - 4 + math.sin(a) * 13), (x + math.cos(a) * R, min(GROUND, y - 4 + math.sin(a) * R * .82)), 100 * i + k, 6, 1.4 if i < 8 else .9, 2 if i < 8 else 1))
        f.glow(hot, VOLT)
    return f
def death(i):
    if i < 2: return hurt(i)
    P = [dict(t=.3, x=9, y=7, bw=17, bh=25, charge=1., eyes=1.4, spread=2.5, sway=7), dict(t=.38, x=8, y=4, bw=25, bh=15, charge=.8, eyes=.3, spread=3, sway=6, tilt=.2), dict(t=.46, x=7, y=-4, bw=22, bh=18, charge=.4, eyes=.9, spread=2, limp=.2), dict(t=.52, x=7, y=-14, bw=22, bh=17, charge=.15, eyes=.4, spread=3, limp=.5, tilt=.12), dict(t=.57, x=7, y=-26, bw=22, bh=16, eyes=.25, spread=5, limp=.8, sway=2, tilt=.15),
      dict(t=.60, x=4, y=-36, bw=26, bh=11, eyes=.12, spread=6.4, limp=1, sway=1.5, tilt=.08), dict(t=.62, x=4, y=-35, bw=24, bh=13.5, eyes=0, spread=6.2, limp=1, sway=1.2, tilt=.06), dict(t=.63, x=4, y=-37, bw=27, bh=10, eyes=0, spread=6.4, limp=1, sway=1, tilt=.05), dict(t=.64, x=4, y=-37.5, bw=28, bh=8.8, eyes=0, spread=6.6, limp=1, sway=1, tilt=.04), dict(t=.645, x=4, y=-38, bw=28.6, bh=8., eyes=0, spread=6.7, limp=1, sway=1, tilt=.04), dict(t=.65, x=4, y=-38, bw=29, bh=7.6, eyes=0, spread=6.8, limp=1, sway=1, tilt=.04)]
    f = figure(**P[min(i - 2, 10)]); f.gone = {12: .14, 13: .36, 14: .60, 15: .84, 16: 9}.get(i, 0); x, y = f.at
    if i == 2: f.glow(np.maximum(bolt((x - 10, y - 20), (x - 34, y - 40), 71, 6, 1.2, 2), bolt((x + 8, y), (x + 36, y + 20), 72, 6, 1.2, 2)), VOLT)
    if i in (7, 9): f.glow(bolt((x - 22, y + 4), (x - 38, y + 5), 80 + i, 4, .9, 1), VOLT)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
