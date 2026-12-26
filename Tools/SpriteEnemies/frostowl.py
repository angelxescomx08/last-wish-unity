"""Búho de Escarcha: it never comes down of its own will. Make it."""
import kit; CANVAS = (224, 160, 134, 144); kit.canvas(*CANVAS)
from kit import *
PLUME = ramp('1c2450', '3f538f', '7d9bc8', 'bcd6ec', 'eaf6fc', 'ffffff'); DARK = ramp('0c0c20', '1c1f42', '353c70', '5a68a4'); ICE = ramp('28508c', '4d8fc6', '92d0ec', 'e2fbff'); BEAK = ramp('2a2030', '6a5048', 'b8904e', 'f4d27a'); EYE = ramp('5a2a08', 'c8741a', 'ffc632', 'fff39a', 'ffffff')
PALETTE = PLUME + DARK + ICE + BEAK
#  wf, wb: each wing by shoulder, wrist and tip; spread: how open its feathers are
BASE = dict(x=0, y=24, r=0., wf=[(-11, -34), (-34, -48), (-60, -40)], wb=[(11, -34), (32, -50), (56, -44)], sp=1., head=0., eye=1., claws=.3, feet=(0, 0), tail=0., look=(-1, 0), beak=0., flakes=(), t=0.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + 2 + p['x'], GROUND - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); R = lambda a, b: (ox + a * c - (b + 24) * s, oy - 24 + a * s + (b + 24) * c)
    def wing(P, lo, sd):
        A, B, C = [R(*q) for q in P]; sp = p['sp']; a0 = math.atan2(C[1] - B[1], C[0] - B[0]); down = math.atan2(1, -.15 * sd)
        for k in range(8):                                     # long feathers: from the tip back to the body
            z = curve([A, B, C], 1 - k * .125); u = k / 7; a = a0 + ((down - a0 + math.pi) % tau - math.pi) * min(1, u * 1.25) * (1 if sp > 0 else 0); L = (25 - 10 * u) * (.55 + .45 * abs(sp)); n = (-math.sin(a), math.cos(a)); e = (z[0] + math.cos(a) * L, z[1] + math.sin(a) * L); w = 4.4
            f.part(poly([(z[0] - n[0] * w, z[1] - n[1] * w), ((z[0] * .3 + e[0] * .7) - n[0] * w * .9, (z[1] * .3 + e[1] * .7) - n[1] * w * .9), e, ((z[0] * .3 + e[0] * .7) + n[0] * w * .9, (z[1] * .3 + e[1] * .7) + n[1] * w * .9), (z[0] + n[0] * w, z[1] + n[1] * w)]), PLUME, .60 + lo - .22 * u + .14 * (np.sin(((X - z[0]) * math.cos(a) + (Y - z[1]) * math.sin(a)) * .8) > .5) * -1, .3)
        for k in range(7): z = curve([A, B, C], .06 + k * .13); f.orb(z[0] + .5, z[1] + 5, 6.2, 6.6, PLUME, lo - .02 + .05 * (k % 2))
        f.limb([A, B, C], (6.6, 5.6, 2.2), PLUME, lo + .10, n=34)
        f.slab([(C[0] - 2, C[1] + 1), (C[0] + 9 * sd, C[1] - 6), (C[0] + 2, C[1] + 4)], ICE, .8, .3); f.slab([(B[0] - 3, B[1] - 3), (B[0] + 2 * sd, B[1] - 13), (B[0] + 3, B[1] - 3)], ICE, .75, .3)
    wing(p['wb'], -.16, 1)
    for k in range(5): a = 1.57 + (k - 2) * .22 + r + p['tail'] * .15; q0 = R(4, -12); f.form([(q0[0] - 3, q0[1]), (q0[0] + math.cos(a) * 21 - 2.4, q0[1] + math.sin(a) * 21), (q0[0] + math.cos(a) * 25, q0[1] + math.sin(a) * 25, 1), (q0[0] + math.cos(a) * 21 + 2.4, q0[1] + math.sin(a) * 21), (q0[0] + 3, q0[1])], PLUME, 3, -.10 + .06 * (k % 2), line=DARK[1])
    for sd in (1, -1):
        q0 = R(sd * 6 - 2, -10); e = (q0[0] + p['feet'][0] - sd * 0, q0[1] + 8 + p['feet'][1]); f.limb([q0, ((q0[0] + e[0]) / 2, (q0[1] + e[1]) / 2 + 1), e], (5, 3.6, 2.4), PLUME, -.05 - .08 * (sd > 0), n=14)
        for k in range(3): a = 1.7 + (k - 1) * (.35 + .5 * p['claws']) + (.7 if p['feet'][0] < -3 else 0); f.limb([e, (e[0] + math.cos(a) * 4.4, e[1] + math.sin(a) * 4.4), (e[0] + math.cos(a + .5) * 8.4, e[1] + math.sin(a + .5) * 8.4)], (1.9, 1.6, .5), DARK, .15, n=12)
    m = f.form([R(-13, -36), R(-15, -24), R(-9, -10), R(1, -5), R(10, -10), R(15, -24), R(13, -36), R(0, -44)], PLUME, 11, .02)
    for j in range(5):
        for k in range(-2, 3):
            z = R(k * 5.4 + (j % 2) * 2.7 - 1.3, -31 + j * 5); g = (np.abs(((X - z[0]) / 2.6) ** 2 + ((Y - z[1]) / 2.6) ** 2 - .8) < .5) & (Y > z[1]) & m; f.flat(g, PLUME[1] if j < 3 else PLUME[2])
    hx_, hy_ = R(-1 + p['head'], -46); h = r * .6 + p.get('hr', 0); hc, hs = math.cos(h), math.sin(h); Q = lambda a, b: (hx_ + a * hc - b * hs, hy_ + a * hs + b * hc)
    f.form([Q(-14, -4), Q(-15, -17) + (1,), Q(-5, -12)], PLUME, 3, .06); f.form([Q(5, -12), Q(15, -17) + (1,), Q(14, -4)], PLUME, 3, -.06)
    hd = f.form([Q(-15, 0), Q(-11, -10), Q(0, -12.6), Q(11, -10), Q(15, 0), Q(10, 9), Q(0, 12), Q(-10, 9)], PLUME, 9, .06); o = p['eye']; lx, ly = p['look']
    for ex in (-6.4, 6.): z = Q(ex, 0); f.orb(z[0], z[1], 7.6, 7.8, PLUME, .14); f.orb(z[0], z[1], 5., 5., DARK, -.1); f.eye(z[0], z[1], 4.2, 4.2, EYE, o, .12 * (1 if ex < 0 else -1), DARK[0]); f.flat((np.hypot(X - z[0] - lx, Y - z[1] - ly) < 1.5) & f.lit, DARK[0])
    f.form([Q(-14, -5), Q(-6, -6.4), Q(0, -1.6), Q(6, -6.6), Q(14, -5), Q(6, -9.4), Q(0, -6), Q(-6, -9.4)], DARK, 2, .22); b = p['beak']; f.form([Q(-3, 1), Q(3, 1), Q(2.2, 5), Q(-1, 9) + (1,), Q(-3, 5)], BEAK, 3, .16)
    if b > .1: z = Q(0, 9 + b * 2); f.form([(z[0] - 2.2, z[1] - 1), (z[0] + 2.4, z[1] - 1), (z[0], z[1] + 2 + b * 3)], BEAK, 2, -.05)
    wing(p['wf'], .05, -1)
    for x, y, z in p['flakes']: sparks(f, [(CX + x, GROUND + min(-1, y), z)], FROST)
    f.p = p; return f
def flap(k, lift=1.):                                          # k 0..1: one beat. The wrist leads, the tip lags
    a, b = math.sin(tau * k), math.sin(tau * (k - .17)); return dict(wf=[(-11, -34 - a * lift), (-33 + 3 * abs(a), -42 - 15 * a * lift), (-58 + 5 * abs(b), -33 - 27 * b * lift)], wb=[(11, -34 - a * lift), (32 - 3 * abs(a), -43 - 15 * a * lift), (55 - 5 * abs(b), -35 - 27 * b * lift)])
def snow(t, n=6): return [(-46 + 17 * k + 5 * math.sin(tau * (t + k * .3)), -86 + ((t + k * .19) % 1) * 84, 1.2 if k % 3 == 0 else .8) for k in range(n)]
def idle(i):
    t, b, l, l2, l3 = sway(i); k = (t * 2) % 1
    return figure(t=t, y=24 - 3.4 * math.sin(tau * (k - .22)), **flap(k), tail=math.sin(tau * (k - .4)), feet=(0, .8 * math.sin(tau * (k - .3))), hr=.10 * b, eye={5: .4, 6: .08, 7: .5}.get(i, 1.), look=(-1 + .8 * l3, 0), flakes=snow(t))
AT = steps(BASE, None, dict(x=4, y=30, r=.10, **flap(.18), claws=.6), dict(x=9, y=40, r=.26, wf=[(-11, -36), (-26, -62), (-44, -80)], wb=[(11, -36), (28, -64), (44, -80)], claws=.9, feet=(-1, -2), eye=1.2), dict(x=10, y=44, r=.32, wf=[(-11, -37), (-22, -66), (-36, -86)], wb=[(11, -37), (25, -68), (37, -86)], beak=.5), dict(x=-26, y=8, r=-.38, wf=[(-11, -34), (-24, -58), (-26, -84)], wb=[(11, -34), (30, -56), (47, -76)], feet=(-15, -5), claws=1.4, beak=1., eye=1.3, look=(-1.6, .8), tail=-1.5), dict(x=-31, y=4, r=-.30, feet=(-13, 1), claws=.5, wf=[(-11, -34), (-32, -50), (-46, -70)], wb=[(11, -34), (33, -48), (53, -62)]), dict(x=-25, y=12, r=-.06, wf=[(-11, -34), (-36, -38), (-62, -30)], wb=[(11, -34), (35, -38), (60, -30)], feet=(-5, 1), beak=.3, tail=1.), dict(x=-15, y=20, r=.10, **flap(.72), feet=(0, 2), eye=1., beak=0, claws=.3, look=(-1, 0)), dict(x=-6, y=25, r=.04, **flap(.9), feet=(0, 0)), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], flakes=snow(i / 24))
    if i in (4, 5):
        for k in range(3): sweep(f, CX - 38 + k * 5, GROUND - 30, 30, (4.6, 3.6)[i - 4], (2.4, 2.)[i - 4], 3.2, (1., .6)[i - 4], FROST)
    return f
CT = steps(BASE, None, dict(y=26, wf=[(-11, -34), (-26, -40), (-34, -28)], wb=[(11, -34), (26, -40), (34, -28)], eye=.6), dict(y=27, wf=[(-11, -34), (-18, -32), (-14, -16)], wb=[(11, -34), (18, -32), (14, -16)], sp=.7, eye=.2), dict(y=29, eye=.1), dict(y=33, wf=[(-11, -36), (-32, -56), (-56, -70)], wb=[(11, -36), (32, -57), (54, -71)], sp=1., eye=1.4, beak=.6), dict(y=34, wf=[(-11, -36), (-34, -50), (-64, -52)], wb=[(11, -36), (34, -51), (61, -54)], beak=1., eye=1.5), dict(y=33, wf=[(-11, -35), (-35, -42), (-64, -34)], wb=[(11, -35), (35, -43), (61, -37)]), dict(y=31, wf=[(-11, -34), (-33, -32), (-56, -16)], wb=[(11, -34), (33, -33), (54, -19)], beak=.7), dict(y=28, **flap(.8), beak=.3, eye=1.2), dict(y=26, **flap(.95), beak=0., eye=1.), dict(y=24, **flap(.05)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(CT[i])
    if 4 <= i <= 9:                                             # the frost it shakes off its wings
        k = i - 4; o = (CX, GROUND - 58); sparks(f, [(o[0] + math.cos(a * .55 + k * .12) * (20 + k * 9 + a % 3 * 5), o[1] + math.sin(a * .55 + k * .12) * (14 + k * 6 + a % 3 * 4), 1.3 if a % 2 else .9) for a in range(12)], FROST); d = np.hypot((X - o[0]) / 1.4, Y - o[1]); f.glow(np.where((np.abs(d - 14 - k * 7) < 1.2) & ~f.solid & CHECK, .8 - .12 * k, 0), FROST)
    return f
HT = steps(BASE, dict(x=5, y=28, r=.30, wf=[(-11, -34), (-26, -52), (-48, -58)], wb=[(11, -34), (30, -50), (36, -72)], eye=.2, beak=.8, claws=1., feet=(-3, 2), tail=1.2), dict(x=11, y=26, r=.52, wf=[(-11, -34), (-28, -44), (-52, -44)], wb=[(11, -34), (27, -54), (27, -78)], eye=.1, beak=1.1), dict(x=10, y=20, r=.26, wf=[(-11, -34), (-32, -38), (-56, -28)], wb=[(11, -34), (32, -46), (46, -62)], eye=.5, beak=.6), dict(x=6, y=17, r=-.04, **flap(.75, 1.2), eye=.8, beak=.3, claws=.5, feet=(0, 1)), dict(x=3, y=20, r=-.06, **flap(.0, 1.2), eye=1., beak=0.), dict(x=1, y=24, r=0., **flap(.2), claws=.3, tail=0), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], flakes=[(-20 + k * 9 + i * (k - 3) * 2, -62 + (k * 11) % 24 + i * i * 2, 1.2) for k in range(7)] if i < 5 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, y=34, r=.1, wf=[(-11, -36), (-24, -62), (-38, -84)], wb=[(11, -36), (26, -62), (38, -84)], eye=1.4, beak=1.2), dict(y=30, r=.5, wf=[(-11, -34), (-20, -58), (-18, -82)], wb=[(11, -34), (32, -50), (44, -72)], eye=.8, beak=.8, sp=.8), dict(y=18, r=1.0, wf=[(-11, -34), (-26, -52), (-42, -66)], wb=[(11, -34), (20, -56), (14, -78)], eye=.5), dict(y=4, r=1.45, wf=[(-11, -34), (-28, -46), (-44, -58)], wb=[(11, -34), (14, -56), (2, -72)], eye=.35, beak=.5), dict(y=-6, r=1.75, wf=[(-11, -34), (-30, -40), (-48, -38)], wb=[(11, -34), (6, -52), (-10, -62)], eye=.2, feet=(3, -3)), dict(y=-8, r=1.85, wf=[(-11, -34), (-31, -34), (-50, -26)], wb=[(11, -34), (2, -50), (-15, -56)], eye=.12, beak=.3), dict(y=-9, r=1.88, eye=.06), dict(eye=.03))
def death(i):
    f = figure(DT[min(i, 9)], flakes=snow(i / 24, 4)); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (6, 7, 8): dust(f, CX + 14, GROUND + 1, 10, (24, 34, 42)[i - 6], (1., .8, .4)[i - 6], 5, ICE, .4)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
