"""Reloj de Arena: every card you play is a grain. It is counting them."""
import kit; CANVAS = kit.SMALL; kit.canvas(*CANVAS)
from kit import *
BRASS = ramp('24121a', '5a3320', '9a6428', 'd79c3a', 'f8d876', 'fffbd8'); GLASS = ramp('10203a', '1f4460', '3f7c96', '8fc6d0', 'e6fbf6'); SAND = ramp('5a2a14', 'b0651f', 'f0aa3a', 'ffe08a', 'fffbe0'); WOOD = ramp('190f18', '3a2228', '64403a', '966a50')
PALETTE = BRASS + GLASS + WOOD
#  top: sand left above (0..1). turn: the whole thing upside down. legs: hip offsets of the four little feet
BASE = dict(x=0, y=0, r=0., sq=1., top=.55, eye=1., look=(-1.4, 0), armF=[(-17, -34), (-27, -30), (-32, -22), (-36, -14)], armB=[(17, -34), (27, -31), (31, -23), (33, -14)], l1=(-9, 0), l2=(9, 0), mouth=.2, t=0., hot=1., crack=0., sand=())
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - 42 - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); sq = p['sq']; R = lambda a, b: (ox + a * c - b * s * sq, oy + a * s + b * c * sq); U, V = (X - ox) * c + (Y - oy) * s, (-(X - ox) * s + (Y - oy) * c) / sq
    base = R(0, 30)
    for k, lo in (('l2', -.14), ('l1', .02)): d = p[k]; b = (base[0] + d[0] * .7, base[1]); e = (base[0] + d[0] * 1.35 + (d[1] * .3), min(GROUND, GROUND - max(0, p['y']) + d[1])); f.limb([b, ((b[0] + e[0]) / 2 + (4 if d[0] > 0 else -4), (b[1] + e[1]) / 2 - 1), e], (3.4, 2.8, 2.6), BRASS, lo, n=20); f.form([(e[0] - 7, e[1] + 1), (e[0] - 4, e[1] - 4), (e[0] + 3, e[1] - 4), (e[0] + 4, e[1] + 1)], WOOD, 3, lo + .1)
    def arm(P, lo):
        P = [R(*q) for q in P]; f.limb(P, (2.7, 2.4, 2.3, 2.2), BRASS, lo, lambda q, d: .16 * (np.sin(q * 60) > .3), n=30); e = P[-1]; a = math.atan2(P[-1][1] - P[-2][1], P[-1][0] - P[-2][0]); f.orb(e[0], e[1], 4., 3.8, WOOD, lo + .1)
        for k in (-1, 0, 1): f.limb([e, (e[0] + math.cos(a + k * .6) * 7, e[1] + math.sin(a + k * .6) * 7)], (1.9, 1.3), WOOD, lo + .15, n=10)
    arm(p['armB'], -.12)
    # back posts, the glass, the sand
    for a in (-9, 11): f.limb([R(a, -30), R(a, 30)], (1.6, 1.6), BRASS, -.22, n=30)
    prof = 17.5 * np.sqrt(np.clip(np.abs(np.sin(np.clip(np.abs(V), 0, 28) / 28 * math.pi * .60)), 0, 1)) * (np.abs(V) < 28) * np.where(np.abs(V) > 21, np.sqrt(np.clip(1 - ((np.abs(V) - 21) / 9.) ** 2, 0, 1)), 1) + 2.2; g = (np.abs(U) < prof) & (np.abs(V) < 28); un = U / np.maximum(prof, 1); f.part(g, GLASS, .16 + .26 * np.abs(un) ** 3 + .10 * (un < 0))
    k = p['top']; hot = np.zeros((H, W)); t = p['t']; inn = g & (np.abs(un) < .86); up, dn = (V < 0), (V > 0)
    lv = -26 + 24 * (1 - k); surf = V > lv + 3.2 * np.abs(un) ** 1.4 * (1 if k < .97 else 0) - 2.6 * (1 - np.abs(un)) * 0; hot = np.where(inn & up & surf, .62 + .22 * noise(X * .6, Y * .6 - t * 3, 5), hot); lv = 26 - 24 * (1 - k); hot = np.where(inn & dn & (V > lv - 6 * (1 - np.abs(un)) + 2), .52 + .24 * noise(X * .6, Y * .6, 6), hot)
    if 0.02 < k: hot = np.where(inn & (np.abs(U + .3 * np.sin(V + t * 30)) < 1.1) & (V > -4) & (V < lv - 3), .95, hot)
    f.glow(hot * p['hot'], SAND)
    st = g & (np.abs(un + .62) < .10) & (np.abs(np.abs(V) - 14) < 9); f.flat(st, GLASS[4]); st = g & (np.abs(un - .72) < .07) & (np.abs(np.abs(V) - 13) < 6); f.flat(st, GLASS[3])
    # it looks out of the upper bulb and grins out of the neck
    o = p['eye']; lx, ly = p['look']
    for ex, sl in ((-6.4, .25), (5.4, -.25)):
        e = ((U - ex) / 4.6) ** 2 + ((V + 15) / (4.4 * max(.15, min(1.15, o)))) ** 2 < 1; e &= V + 15 > -4 * o + sl * (U - ex); f.flat(e, (14, 8, 20)); f.glow(np.where(e, (.5 + .6 * o) * (1.1 - np.hypot(U - ex - lx, V + 15 - ly) / 4.4), 0), FROST)
    m = p['mouth']; q0 = U / 9.; z = (np.abs(q0) < 1) & (np.abs(V - 9 + 2.4 * q0 ** 2 * (1 - 2 * (m > 0)) * -1) < 1.2 + 4.4 * m * np.sqrt(np.clip(1 - q0 * q0, 0, 1))) & g; f.flat(z, (14, 8, 20)); f.ink(z & (np.abs((U / 3.) % 1 - .5) < .34) & (m > .1), GLASS, np.full((H, W), .95), 0)
    if p['crack'] > 0:
        rng = np.random.default_rng(4)
        for j in range(int(3 + 5 * p['crack'])): a = rng.uniform(0, tau); q1 = R(rng.uniform(-8, 8), rng.uniform(-20, 20)); q2 = (q1[0] + math.cos(a) * 7, q1[1] + math.sin(a) * 7); a += rng.uniform(-.8, .8); f.stroke([q1, q2, (q2[0] + math.cos(a) * 6, q2[1] + math.sin(a) * 6)], GLASS[4], .5, g, 14)
    # frame: two crowned lids and twisted posts
    for a in (-18, 18): f.limb([R(a, -29), R(a * 1.04, 0), R(a, 29)], (2.6, 2.3, 2.6), BRASS, .06 - .10 * (a > 0), lambda q, d: .20 * (np.sin(q * 50 + d * 2.) > .2) - .06, n=50); f.orb(*R(a * 1.04, 0), 3.6, 3.4, BRASS, .1)
    for sg in (-1, 1):
        f.form([R(-22, sg * 28) + (1,), R(22, sg * 28) + (1,), R(23, sg * 33), R(19, sg * 36) + (1,), R(-19, sg * 36) + (1,), R(-23, sg * 33)], BRASS, 4, .05); f.stroke([R(-20, sg * 32), R(20, sg * 32)], BRASS[1], .7)
        for j in range(5): f.orb(*R(-15 + j * 7.5, sg * 32), 1.5, 1.4, BRASS, .3)
    f.form([R(-8, -35), R(-6, -42), R(0, -46), R(6, -42), R(8, -35)], BRASS, 4, .1); f.glow(np.where(np.hypot(*(np.array([X, Y]) - np.array(R(0, -41)).reshape(2, 1, 1))) < 2.4, .9, 0), FROST)
    arm(p['armF'], .06)
    for x, y, k_ in p['sand']: sparks(f, [(CX + x, GROUND + min(-1, y), k_)], SAND)
    f.p = p; f.R = R; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); st = abs(math.sin(tau * t))
    return figure(t=t, y=1.4 * st, r=.05 * math.sin(tau * t), sq=1 - .012 * (1 - st), top=.55, l1=(-9, -2.6 * max(0, b)), l2=(9, -2.6 * max(0, -b)), armF=[(-17, -34 + 12), (-27, -20 - 1. * l), (-32, -12 - 2 * l2), (-36 - 1 * l2, -4 - 3 * l2)], armB=[(17, -22), (27, -20 + 1. * l), (31, -12 + 2 * l2), (33 + 1 * l2, -4 + 3 * l2)], look=(-1.4 + 1.2 * l3, 0), eye={12: .3, 13: .1, 14: .5}.get(i, 1.), mouth=.18 + .06 * b)
BASE.update(armF=[(-17, -22), (-27, -20), (-32, -12), (-36, -4)], armB=[(17, -22), (27, -20), (31, -12), (33, -4)])
AT = steps(BASE, None, dict(x=4, r=.16, armF=[(-17, -22), (-25, -30), (-23, -40), (-17, -48)], l1=(-9, -3), mouth=.1), dict(x=8, y=2, r=.36, armF=[(-17, -22), (-20, -36), (-10, -48), (2, -54)], armB=[(17, -22), (28, -14), (36, -6), (43, 1)], l1=(-9, -8), eye=1.1), dict(x=8, y=6, r=.44, armF=[(-17, -22), (-18, -38), (-5, -50), (10, -54)], l1=(-10, -10), l2=(8, -3), mouth=.5), dict(x=-15, y=1, r=-.46, sq=1.04, armF=[(-17, -22), (-32, -24), (-44, -16), (-52, -4)], armB=[(17, -22), (28, -30), (34, -40), (36, -50)], l1=(-14, 0), l2=(16, 0), mouth=.8, eye=1.3, look=(-2, .6), hot=1.2), dict(x=-17, y=0, r=-.52, sq=.98, armF=[(-17, -22), (-31, -20), (-41, -9), (-46, 4)], mouth=.6), dict(x=-13, r=-.3, sq=1., armF=[(-17, -22), (-30, -20), (-38, -11), (-43, 1)], armB=[(17, -22), (28, -25), (34, -30), (38, -38)], hot=1.), dict(x=-7, r=-.08, y=2, l1=(-9, 0), l2=(10, -4), armF=[(-17, -22), (-28, -21), (-34, -13), (-39, -4)], armB=BASE['armB'], mouth=.3, eye=1.), dict(x=-3, r=.06, y=0, l1=(-9, -3), l2=(9, 0), armF=BASE['armF'], mouth=.2), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12, sand=[(-50 - (k * 11) % 34 - (i - 4) * 6, -20 - (k * 17) % 46 + 4 * (i - 4) ** 2, 1.2 if k % 2 else .8) for k in range(10)] if i in (4, 5, 6) else ())
    if i == 4: sweep(f, CX - 10, GROUND - 48, 58, 5.2, 2.8, 11, 1., SAND)
    if i == 5: sweep(f, CX - 10, GROUND - 48, 57, 3.6, 2.3, 7, .6, SAND)
    return f
def cast(i):                                                    # it turns itself over, and the count begins again
    if i in (0, 11): return idle(0)
    k = i - 1; r = (-.10, -.22, .25, 1.15, 2.2, 3.14, 3.34, 3.10, 3.14, 3.14)[k]; y = (0, -1, 8, 16, 17, 9, -2, 1, 0, 0)[k]; up = r > 1.57; F_ = (-1 if up else 1); rr = r - math.pi if up else r; top = (.45, .4, .3, .25, .2, .85, .8, .74, .68, .62)[k]
    f = figure(BASE, y=y, r=rr, sq=(.98, .95, 1.05, 1., 1., 1.03, .93, 1.02, .99, 1.)[k], top=top, t=i / 12, l1=(-9, 0 if y <= 1 else -y * .25), l2=(9, 0 if y <= 1 else -y * .4), eye=(.6, .4, 1.2, 1.3, 1.3, 1.2, .5, 1.1, 1., 1.)[k], mouth=(.1, .05, .6, .9, .9, .6, .2, .4, .3, .2)[k], hot=1 + .35 * (3 <= k <= 6), armF=[(-17, -22), (-27, -20 - (6 if 2 <= k <= 6 else 0)), (-33, -12 - (16 if 2 <= k <= 6 else 0)), (-37, -4 - (28 if 2 <= k <= 6 else 0))], armB=[(17, -22), (27, -20 - (6 if 2 <= k <= 6 else 0)), (32, -12 - (16 if 2 <= k <= 6 else 0)), (35, -4 - (28 if 2 <= k <= 6 else 0))])
    if 3 <= i <= 7: q = i - 3; sweep(f, CX, GROUND - 44, 52, (3.4, 2.6, 1.4, .2, -1.)[q] + 1.6, (3.4, 2.6, 1.4, .2, -1.)[q], 8, .9 - .1 * q, SAND); sweep(f, CX, GROUND - 44, 52, (3.4, 2.6, 1.4, .2, -1.)[q] + 1.6 + math.pi, (3.4, 2.6, 1.4, .2, -1.)[q] + math.pi, 8, .9 - .1 * q, SAND)
    return f
HT = steps(BASE, dict(x=5, y=2, r=.24, eye=.2, mouth=.7, crack=.5, l1=(-10, -6), armF=[(-17, -22), (-28, -26), (-36, -30), (-44, -32)], armB=[(17, -22), (26, -30), (28, -40), (26, -50)]), dict(x=10, y=3, r=.44, eye=.1, mouth=.9, crack=.8, l1=(-12, -11), armF=[(-17, -22), (-28, -30), (-38, -36), (-48, -38)], armB=[(17, -22), (25, -32), (24, -43), (18, -52)]), dict(x=9, y=0, r=.24, eye=.5, mouth=.6, crack=.7, l1=(-10, -5), armF=[(-17, -22), (-28, -24), (-37, -24), (-45, -20)]), dict(x=6, r=-.08, eye=.8, mouth=.3, crack=.4, l1=(-9, 0), l2=(10, -4), armF=BASE['armF'], armB=[(17, -22), (27, -24), (33, -20), (39, -14)]), dict(x=3, r=-.05, eye=1., mouth=.2, crack=.2, l2=(9, 0), armB=BASE['armB']), dict(x=1, r=.02, crack=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, sand=[(-14 + k * 6, -70 + (k * 13) % 30 + i * i * 4, .9) for k in range(6)] if i < 4 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, y=0, r=.14, eye=1.3, mouth=1., crack=1., top=.4, l1=(-9, 0), hot=1.3), dict(r=-.12, crack=1.3, top=.2, eye=1., hot=1.4), dict(r=.08, crack=1.6, top=.08, eye=.8, mouth=.7, armF=[(-17, -22), (-25, -14), (-26, -4), (-24, 6)], armB=[(17, -22), (25, -14), (26, -4), (24, 6)], hot=1.6))
def death(i):                                                   # the glass gives way and the time runs out over the floor
    if i < 5: return figure(DT[i], t=i / 12)
    k = i - 5; f = Fig(); g = min(1, k / 4); d = ((X - CX - 8) / (16 + 26 * g)) ** 2 + np.where(Y < GROUND, ((Y - GROUND) / (15 - 7 * g)) ** 2, ((Y - GROUND) / 3) ** 2); q = d < 1 + .1 * np.sin(X * .7)
    for sg, a, b, r in ((1, 8 - 3 * g, -3, .0), (-1, 8 + 22 * g, -60 + 56 * min(1, (k + 1) / 3) ** 2, .3 + 1.25 * g)):
        c, s = math.cos(r), math.sin(r); R = lambda u, v: (CX + a + u * c - v * s, min(GROUND + 1, GROUND + b + u * s + v * c)); f.form([R(-22, -4) + (1,), R(22, -4) + (1,), R(23, 1), R(19, 4) + (1,), R(-19, 4) + (1,), R(-23, 1)], BRASS, 4, .05); [f.orb(*R(-15 + j * 7.5, 0), 1.5, 1.4, BRASS, .3) for j in range(5)]
    f.glow(np.where(q, (.45 + .3 * noise(X * .6, Y * .6, 6) + .2 * (Y < GROUND - 8 + 5 * g)) * max(.25, 1 - k * .08), 0) * ~f.solid, SAND)
    for j in range(9):
        a = j * tau / 9 + .4; v = 12 + 6 * ((j * 5) % 4); q1 = k + 1.; x, y = CX + 8 + math.cos(a) * v * q1 * .55, min(GROUND - 1, GROUND - 42 + math.sin(a) * v * q1 * .45 + 2.8 * q1 * q1); z = 4 + j % 3; b = a + k * .9 * (y < GROUND - 1); f.part(poly([(x + math.cos(b) * z, y + math.sin(b) * z), (x + math.cos(b + 2.2) * z * .7, y + math.sin(b + 2.2) * z * .7), (x + math.cos(b + 4) * z * .8, y + math.sin(b + 4) * z * .8)]), GLASS, np.full((H, W), .55 + .15 * (j % 3)), 0)
    if k < 2: f.glow(blast(CX + 8, GROUND - 42, (24, 34)[k], (1.2, .6)[k], k + 3) * ~f.solid, SAND)
    f.gone = {12: .10, 13: .30, 14: .55, 15: .85, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
