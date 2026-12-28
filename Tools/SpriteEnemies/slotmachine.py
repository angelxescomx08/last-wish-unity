"""Tragaperras Manca: two reels to look at you and a tray to smile with. It has one arm, and everybody has pulled it."""
import kit; CANVAS = (224, 160, 134, 144); kit.canvas(*CANVAS)
from kit import *
from fair import At, clips
RED = ramp('1e0814', '4e1024', '8e1c30', 'cc3a3a', 'f47a56'); BRASS = ramp('2a160c', '6a3c14', 'b07a24', 'ecc04a', 'fff2a8'); STEEL = ramp('1a1a2c', '3e4260', '7a86a8', 'c4d2e4', 'ffffff'); IVORY = ramp('5a4a48', 'a89a86', 'e8dcc0', 'fffaea')
PALETTE = RED + BRASS + STEEL + IVORY; LAMP = ramp('5a2a08', 'c8781c', 'ffce50', 'fff6b8', 'ffffff'); GREEN = ramp('10401c', '2c9a3c', '8cf070', 'f0ffd0')
def figure(p, t):
    f = Fig(); A = At(p, CX, GROUND); s = lambda k: math.sin(tau * (t - k)); spin = p['spin']; mo = p['mouth']; hot = p['lamps']
    for x in (-16, 14): f.form([A(x - 6, 12), A(x - 9, 0), A(x + 7, 0), A(x + 6, 12)], BRASS, 5, 0, soft=False); f.orb(*A(x - 3, 3), 7, 4.2, BRASS, .08)
    f.form([A(24, 10), A(33, 16), A(33, 74), A(22, 82)], RED, 6, -.22, soft=False)                                  # the side
    f.form([A(-28, 8), A(25, 8), A(25, 78), A(-28, 78)], RED, 7, .02, soft=False)
    f.form([A(-30, 6), A(27, 6), A(27, 14), A(-30, 14)], BRASS, 4, .02, soft=False); f.form([A(-30, 74), A(27, 74), A(27, 80), A(-30, 80)], BRASS, 3, .1, soft=False)
    f.form([A(-27, 79), A(-24, 94), A(-12, 104), A(0, 107), A(12, 103), A(22, 93), A(25, 79)], RED, 8, .04)         # the crown
    f.form([A(-16, 82), A(-13, 93), A(0, 98), A(12, 92), A(14, 82)], BRASS, 5, .02); q = [A(-6, 94), A(6, 94), A(-1, 84)]; f.stroke(q[:2], RED[1], 1.3); f.stroke(q[1:], RED[1], 1.3)
    f.form([A(-25, 42), A(22, 42), A(22, 71), A(-25, 71)], BRASS, 3, .06, soft=False)                                # the window
    for j, x in enumerate((-22, -7.2, 7.6)):
        W0 = [A(x, 45), A(x + 12.6, 45), A(x + 12.6, 68), A(x, 68)]; m = poly(W0); c = A(x + 6.3, 56.5); dy = (Y - c[1]) / 12
        f.part(m, IVORY, .95 - .55 * dy ** 2 - .12 * (dy > 0))
        if spin > .05:
            for k in range(5): z = ((k * 5.2 + p['i'] * 7 * (1 + j * .4)) % 24) - 12; f.stroke([(c[0] - 4.6, c[1] + z), (c[0] + 4.6, c[1] + z)], (RED[3], BRASS[2], STEEL[1])[(k + j) % 3], 1.3, m)
        elif j < 2:
            r = p['eye']; mm = ((X - c[0]) / 4.4) ** 2 + ((Y - c[1]) / (6.4 * max(.12, r))) ** 2 < 1; f.flat(mm & m, RED[0])
            f.glow(np.where(mm & m, 1.15 - np.hypot(X - c[0] + 1.2, Y - c[1]) / 7, 0), GREEN if p['win'] else LAMP); f.stroke([(c[0] - 6, c[1] - (12 if p['win'] else 7 + (3 if j == 0 else 8))), (c[0] + 6, c[1] - (12 if p['win'] else 7 + (8 if j == 0 else 3)))], RED[0], 1.2, m)
        else:
            f.stroke([(c[0] - 4, c[1] - 6), (c[0] + 4, c[1] - 6)], RED[2], 1.5, m); f.stroke([(c[0] + 4, c[1] - 6), (c[0] - 1, c[1] + 7)], RED[2], 1.5, m)
    for k in range(7):                                                                                              # the lamps of its crown run around it
        a = math.pi * (.06 + .147 * k); z = A(-1 + 24 * math.cos(a), 81 + 22.5 * math.sin(a)); on = hot > .5 or (int(t * 12) + k) % 3 == 0; f.orb(z[0], z[1], 2.6, 2.6, BRASS, .05)
        if on: f.glow(np.where(np.hypot(X - z[0], Y - z[1]) < 2.2, .9 + .2 * hot, 0), LAMP)
    T = [A(-20, 34 + mo), A(17, 34 + mo), A(17, 19 - 5 * mo), A(-20, 19 - 5 * mo)]; f.form([(T[0][0] - 3, T[0][1] - 3), (T[1][0] + 3, T[1][1] - 3), (T[2][0] + 3, T[2][1] + 3), (T[3][0] - 3, T[3][1] + 3)], BRASS, 3, .05, soft=False); m = poly(T); f.flat(m, RED[0])
    f.teeth((T[0][0], T[0][1]), (T[1][0], T[1][1]), 7, 5.4, IVORY, .8); f.teeth((T[2][0], T[2][1]), (T[3][0], T[3][1]), 6, 4.6, IVORY, .6)
    if p['tray'] > 0:
        for k in range(6): z = A(-15 + k * 6, 20 - 4 * mo + 2.5 * (k % 2)); f.orb(z[0], z[1], 3.2, 2.6, BRASS, .3)
    h = p['arm']; J = A(-30, 50); K = (J[0] + math.cos(h[0]) * 17 * h[2], J[1] - math.sin(h[0]) * 17 * h[2]); B = (K[0] + math.cos(h[1]) * 22 * h[2], min(GROUND - 6, K[1] - math.sin(h[1]) * 22 * h[2]))
    f.orb(J[0] + 2, J[1], 6.5, 7.5, BRASS, .02); f.limb([J, K, B], (3.6, 3., 2.6), STEEL, .05); f.orb(K[0], K[1], 4., 4., BRASS, .1); m, _, _ = f.orb(B[0], B[1], 8.2, 8.2, RED, .12); f.flat(np.hypot(X - B[0] + 3, Y - B[1] + 3.4) < 1.7, IVORY[3])
    for k in range(p['coins'][0]):                                                                                  # what it spits
        u = p['coins'][1]; a = 2.75 + .16 * math.sin(k * 2.3); z = A(-20, 27); x = z[0] + math.cos(a) * (14 + u * (26 + k * 9)); y = min(GROUND - 1, z[1] - math.sin(a) * u * (22 + k * 5) + 26 * u * u + 3 * (k % 3)); w = abs(math.cos(u * 7 + k)); f.orb(x, y, 1.2 + 3 * w, 3.8, BRASS, .22)
    if p['gone_lamp']: pass
    f.p = p; return f
UP = (1.9, 1.75, 1.)
KEYS = dict(spin=dict(rest=0, attack=[0, 1, 1, 1, 1, 0, 0, 0, 0, 0], cast=[0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0], hurt=[1, 1, 1, 0, 0, 0, 0], death=[1, 1, 1, 1, 1, 0]), win=dict(rest=False, cast=[False] * 6 + [True] * 5 + [False]),
    mouth=dict(rest=.1, idle=lambda t: .1 + .1 * max(0, math.sin(tau * t)), attack=[.1, .2, .5, .8, 1.2, 1.1, .8, .4, .2, .1], cast=[.1, .1, .2, .2, .4, .7, 1., 1.1, .9, .5, .2, .1], hurt=[1., 1.1, .8, .4, .2, .1, .1], death=[1, 1.1, 1.3, 1.2, 1., .8, .7, .6, .5, .5]),
    lamps=dict(rest=0, cast=[0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0], attack=[0, 0, 0, 1, 1, 0, 0, 0, 0, 0]), eye=dict(rest=1., idle=lambda t: .1 if .6 < t < .66 else 1., hurt=[.3, .2, .4, .8, 1, 1, 1], death=[.4, .3, 1.2, .7, .5, .3, .2, .15, .1, .1]), tray=dict(rest=0, cast=[0] * 6 + [1] * 5 + [0], death=[1]), gone_lamp=dict(rest=0),
    arm=dict(rest=UP, idle=lambda t: (1.9 + .06 * math.sin(tau * t), 1.75 + .1 * math.sin(tau * (t - .15)), 1.), attack=[UP, (1.6, 1.3, 1.), (1.2, .8, 1.), (1.1, .6, 1.05), (3.0, 3.3, 1.35), (3.5, 3.8, 1.3), (3.2, 3.5, 1.1), (2.6, 2.7, 1.), (2.1, 2., 1.), UP], cast=[UP, (2.4, 2.6, 1.), (3.2, 3.7, 1.), (3.6, 4.2, 1.), (2.2, 1.9, 1.), (1.7, 1.5, 1.), (1.8, 1.4, 1.), (2., 2., 1.), (1.8, 1.4, 1.), (1.9, 1.9, 1.), UP, UP], hurt=[(1.3, .7, 1.), (1., .2, 1.), (1.5, 1.1, 1.), (2., 2.1, 1.), UP, UP, UP], death=[(1.3, .7, 1.), (1., .2, 1.), (1.6, 1.5, 1.1), (2.6, 3., 1.), (3.6, 4.2, .9), (4.2, 4.5, .9), (4.4, 4., .9), (4.4, 3.6, .9), (4.4, 3.4, .9), (4.4, 3.3, .9)]),
    coins=dict(rest=(0, 0), attack=[(0, 0)] * 4 + [(3, .25), (6, .6), (6, .95), (6, 1.2), (0, 0), (0, 0)], death=[(0, 0)] * 3 + [(6, .3), (6, .6), (7, .9), (7, 1.1), (7, 1.2), (7, 1.25), (7, 1.25)]))
CLIPS = clips(figure, KEYS, soft=.45, breath=1.1, sway=.012); STRIKES = dict(attack=[4])
