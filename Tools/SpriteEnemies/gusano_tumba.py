"""Lombriz Enterradora: she has eaten very well all her life. She always takes the hat off first."""
import kit; CANVAS = (248, 144, 150, 126); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('2c1024', '682c46', 'a85468', 'd98c8c', 'f8ccb8'); BAND = ramp('4a1a34', '8a3c54', 'c46c74', 'f0a89c'); MAW = ramp('1a0610', '4c0e22', '8c2036', 'c84c50'); TOOTH = ramp('a88c70', 'ead8b0', 'fffdf0'); EARTH = ramp('150e14', '32222a', '553a34', '7d5a42', 'a88458'); HAT = ramp('08070f', '1a1826', '322f44', '5c5876'); RIBBON = ramp('3a0c1c', '8c2436', 'c84a48'); EYE = ramp('5a2a08', 'c8761a', 'ffc840', 'fff8c8'); GRASS = ramp('10241c', '2c5a2c', '5a9238')
PALETTE = SKIN + BAND + MAW + TOOTH + EARTH + HAT + RIBBON + GRASS
#  sp: her whole body, from the hole to the neck; head: the turn of the mouth; maw: how open; hat: where the hat is when it is not on her (x, y, turn); wave: the food that goes down
BASE = dict(sp=[(12., -2.), (17., -20.), (8., -36.), (-3., -50.), (-13., -57.)], w=(11.5, 11., 10., 9.6, 10.), r=.0, maw=.35, eyes=.8, brow=0., wave=-1., hat=None, tip=0., mound=1., clods=(), tail=None, sleep=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + 2, GROUND + q[1])); mo = p['mound']
    # the hole she lives in, seen from the front: the far lip first
    f.form([(CX - 20, GROUND - 2), (CX - 10, GROUND - 8 * mo), (CX + 12, GROUND - 10 * mo), (CX + 34, GROUND - 7 * mo), (CX + 46, GROUND - 1)], EARTH, 5, -.12, .2)
    if p['tail']:                                                  # the other end, that comes up somewhere else
        T = [G(q) for q in p['tail']]; f.limb(T, (6.5, 5.5, 4., 1.6), SKIN, -.06, lambda q, d: -.16 * (np.abs(((q * 9) % 1) - .5) > .36), n=60)
    S = [G(q) for q in p['sp']]; w = list(p['w'])
    n = 15; wv = p['wave']; tex = lambda q, d: -.17 * (np.abs(((q * n) % 1) - .5) > .37) * (d < .97) + .05 * (np.abs(((q * n) % 1) - .5) < .12)
    t = np.linspace(0, 1, 16); W2 = [np.interp(a, np.linspace(0, 1, len(w)), w) + 3.8 * math.exp(-((a - wv) / .11) ** 2) for a in t]; f.limb(S, W2, SKIN, .03, tex, n=90)
    for a in (.36, .42): q, q2 = curve(S, a - .02), curve(S, a + .02); an = math.atan2(q2[1] - q[1], q2[0] - q[0]); W3 = np.interp(a, t, W2) - .6; f.stroke([(q[0] - math.sin(an) * W3, q[1] + math.cos(an) * W3), (q[0] + 1.4 * math.cos(an), q[1] + 1.4 * math.sin(an)), (q[0] + math.sin(an) * W3, q[1] - math.cos(an) * W3)], BAND[3 if a < .4 else 2], 1.6)              # her belt: earthworms have one
    # head: a sleeve of flesh that opens round, with teeth all the way in
    h = S[-1]; b = curve(S, .93); d = math.atan2(h[1] - b[1], h[0] - b[0]) + p['r']; c, s = math.cos(d), math.sin(d); m = p['maw']; K = lambda u, v: (h[0] + u * c - v * s, h[1] + u * s + v * c); R0 = w[-1]
    f.form([K(-4, -R0 * .98), K(6, -R0 * (1.02 + .12 * m)), K(13, -R0 * (.80 + .42 * m)), K(15.5, 0), K(13, R0 * (.80 + .42 * m)), K(6, R0 * (1.02 + .12 * m)), K(-4, R0 * .98), K(-7, 0)], SKIN, 8, .05)
    f.stroke([K(1, -R0 * .96), K(3.4, 0), K(1, R0 * .96)], SKIN[1], .9)
    o = K(12.6 + 1.5 * m, 0); a, bb = 3.2 + 3.2 * m, R0 * (.62 + .46 * m); q = ball(o[0], o[1], a + 2.2, bb + 2.2, d); f.part(q[0], BAND, q[1] + .1, line=SKIN[0]); q = ball(o[0], o[1], a, bb, d)[0]; f.flat(q, MAW[1]); q2 = ball(o[0] - 1.2 * c, o[1] - 1.2 * s, a * .62, bb * .62, d)[0]; f.flat(q2, MAW[0])
    for k in range(10):                                            # two rings of teeth
        z = k * tau / 10 + .2; e = (o[0] + a * math.cos(z) * c - bb * math.sin(z) * s, o[1] + a * math.cos(z) * s + bb * math.sin(z) * c); i_ = (o[0] + (e[0] - o[0]) * (.42 - .1 * m), o[1] + (e[1] - o[1]) * (.42 - .1 * m)); n1 = math.atan2(i_[1] - e[1], i_[0] - e[0]); f.slab([(e[0] - math.sin(n1) * 1.4, e[1] + math.cos(n1) * 1.4), (e[0] + math.sin(n1) * 1.4, e[1] - math.cos(n1) * 1.4), i_], TOOTH, .8 - .3 * (k % 2), line=MAW[1])
    up = 1 if c < 0 else -1                                        # which side of the neck is the top one
    for u, v, sz in ((3.4, .62, 2.5), (-1.6, .30, 2.9)): q = K(u, v * R0 * up); f.orb(q[0], q[1], sz + .9, sz + .7, SKIN, .1); f.eye(q[0], q[1], sz, sz * .86, EYE, p['eyes'], .3 + .4 * p['brow'], MAW[0], look=(-.8, .2))
    hat(f, *(K(-1.5, (R0 * .92 + 1.4) * up) + (d + (math.pi if up > 0 else 0) + p['tip'],)) if p['hat'] is None else (CX + p['hat'][0], GROUND + p['hat'][1], p['hat'][2]))
    # the near lip of the hole, over her
    f.form([(CX - 26, GROUND + .5), (CX - 17, GROUND - 5 * mo), (CX - 7, GROUND - 6.4 * mo), (CX + 3, GROUND - 4 * mo), (CX + 14, GROUND - 4.6 * mo), (CX + 26, GROUND - 7 * mo), (CX + 40, GROUND - 5 * mo), (CX + 52, GROUND + .5)], EARTH, 5, .06, .3)
    for x, y, r in ((-14, -2, 2.2), (6, -1.6, 1.8), (22, -3.4, 2.6), (38, -2, 2)): f.orb(CX + x, GROUND + y * mo, r, r * .8, EARTH, .2)
    for x in (-20, 31, 44): f.stroke([(CX + x, GROUND - 2 * mo), (CX + x - 1.5, GROUND - 7 * mo)], GRASS[2], .6, np.ones((H, W), bool), 10); f.stroke([(CX + x + 1.4, GROUND - 2 * mo), (CX + x + 3, GROUND - 6 * mo)], GRASS[1], .6, np.ones((H, W), bool), 10)
    for x, y, r in p['clods']: f.orb(CX + x, min(GROUND - r * .7, GROUND + y), r, r * .85, EARTH, .1)
    low = Y > GROUND + .6; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def hat(f, x, y, r):                                               # an undertaker's: tall, with its ribbon, dented
    c, s = math.cos(r), math.sin(r); Q = lambda *L: [(x + u * c - v * s, y + u * s + v * c) for u, v in L]
    f.form(Q((-6.4, 0), (-7.4, -8), (-8, -15.4), (-1, -17), (7, -15.4), (6.2, -8), (6, 0)), HAT, 5, .08); f.form(Q((-6.6, -1), (-7, -5), (0, -4), (6.4, -5), (6.2, -1), (0, 0)), RIBBON, 2, .15); f.form(Q((-13, 1.6), (-9, -1.6), (0, -.4), (9, -1.6), (13, .6), (6, 2.4), (-6, 2.8)), HAT, 2, .16); f.stroke(Q((-5, -14), (-4.6, -7)), HAT[3], .7)
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(sp=[(12, -2), (17 + 1.5 * l, -20), (8 + 2.2 * l2, -36 - .8 * b), (-3 + 1.8 * l3, -50 - 1.4 * b), (-13 + 1.6 * l3, -57 - 1.8 * l2)], r=.06 * l3, maw=.35 + .16 * b, wave=1.1 - 1.4 * ((t * 1.5) % 1) if t < .67 else -1, tip=.05 * l2, eyes={13: .4, 14: .1, 15: .5}.get(i, .8), mound=1 + .02 * b)
AT = steps(BASE, None, dict(sp=[(12, -2), (20, -18), (16, -35), (8, -50), (-2, -60)], r=.1, maw=.2, brow=.5, tip=-.1), dict(sp=[(12, -2), (23, -17), (25, -35), (20, -53), (9, -66)], w=(12, 11.6, 11, 10.4, 10.4), r=.0, maw=.1, brow=1., tip=-.2), dict(sp=[(12, -2), (25, -16), (31, -35), (28, -56), (14, -70)], maw=.7, r=-.1, eyes=1., tip=-.25), dict(sp=[(12, -2), (15, -28), (-4, -52), (-34, -50), (-56, -32)], w=(11.6, 10, 8.4, 8.6, 10.4), maw=1.3, r=-.1, eyes=1.1, tip=.5), dict(sp=[(12, -2), (13, -26), (-8, -46), (-38, -40), (-59, -17)], w=(11.6, 9.8, 8.4, 9., 11.4), r=.0, maw=.5, tip=.65, clods=((-84, -16, 2.6), (-70, -26, 2.), (-92, -8, 1.8), (-52, -20, 1.6))), dict(sp=[(12, -2), (15, -26), (-5, -46), (-33, -41), (-54, -20)], maw=.9, tip=.4, clods=((-94, -10, 2.6), (-74, -30, 2.), (-100, -1, 1.8), (-46, -24, 1.6))), dict(sp=[(12, -2), (18, -24), (5, -44), (-16, -50), (-33, -44)], w=(11.5, 10.6, 9.6, 9.4, 10), maw=.4, brow=.4, tip=.1, r=.05, wave=.8, clods=((-98, -1, 2.6), (-76, -8, 2.))), dict(sp=[(12, -2), (19, -21), (11, -39), (-3, -53), (-16, -58)], maw=.25, tip=-.1, wave=.5, brow=0., eyes=.8, clods=()), dict(sp=[(12, -2), (17, -20), (9, -37), (-2, -51), (-13, -58)], wave=.2, maw=.35, tip=0., r=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5: f.glow(blast(CX - 76, GROUND - 12, 13, 1., 5, .8), HEXED); dust(f, CX - 72, GROUND - 1, 8, 20, 1.1, 3, EARTH[1:])
    if i == 6: dust(f, CX - 72, GROUND - 2, 8, 24, .7, 3, EARTH[1:])
    return f
CT = steps(BASE, None, dict(sp=[(12, -2), (16, -22), (6, -40), (-8, -50), (-19, -48)], r=-.2, maw=.2, tip=.1), dict(sp=[(12, -2), (14, -26), (0, -42), (-20, -42), (-30, -28)], r=-.3, tip=.5, brow=.4, maw=.4), dict(sp=[(12, -2), (12, -28), (-6, -40), (-26, -32), (-32, -12)], r=-.1, maw=.9, hat=(-40, -30, -.5), clods=((-46, -14, 2.), (-20, -16, 1.6))), dict(sp=[(12, -2), (10, -26), (-8, -34), (-26, -22), (-30, 6)], hat=(-46, -46, -1.5), clods=((-54, -20, 2.4), (-14, -24, 2.), (-40, -30, 1.8)), tail=[(36, 2), (40, -10), (46, -16), (52, -14)]), dict(sp=[(12, -2), (8, -22), (-8, -28), (-24, -16), (-28, 10)], hat=(-52, -44, -2.9), tail=[(36, 2), (40, -16), (47, -27), (55, -30)], clods=((-62, -8, 2.4), (-10, -14, 2.), (-46, -34, 1.8)), mound=1.2), dict(sp=[(12, -2), (7, -19), (-8, -24), (-24, -13), (-27, 11)], hat=(-55, -28, -4.4), tail=[(36, 2), (41, -18), (45, -30), (40, -38)], clods=((-66, -1, 2.4), (-6, -1, 2.), (-52, -20, 1.8)), mound=1.3), dict(hat=(-56, -12, -5.6), tail=[(36, 2), (42, -18), (50, -30), (59, -34)], clods=((-54, -6, 1.8),), wave=.5), dict(hat=(-56, -2, -6.28), tail=[(36, 2), (40, -16), (46, -26), (42, -34)], clods=(), wave=.2), dict(sp=[(12, -2), (11, -26), (-6, -38), (-26, -34), (-36, -18)], r=.1, hat=(-55, -2, -6.28), tail=[(36, 2), (39, -6), (43, -11), (48, -12)], maw=.3, mound=1.1, wave=-1), dict(sp=[(12, -2), (16, -23), (4, -41), (-12, -50), (-24, -46)], hat=None, tip=-.3, tail=None, r=0., mound=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (4, 5): dust(f, CX - 30, GROUND - 1, 8, 20, 1. if i == 4 else .6, 2, EARTH[1:])
    return f
HT = steps(BASE, dict(sp=[(12, -2), (21, -20), (18, -37), (10, -54), (3, -64)], r=.55, maw=1.1, eyes=.2, brow=-.8, tip=-.4, clods=((-18, -12, 1.8), (44, -14, 1.6))), dict(sp=[(12, -2), (24, -19), (28, -36), (24, -53), (18, -65)], r=.7, maw=1.2, eyes=.15, hat=(20, -92, .5), clods=((-26, -18, 1.8), (52, -20, 1.6))), dict(sp=[(12, -2), (22, -19), (22, -36), (13, -50), (3, -56)], r=.2, maw=.7, eyes=.5, hat=(16, -100, 1.1), clods=((-34, -8, 1.8), (58, -8, 1.6))), dict(sp=[(12, -2), (17, -20), (10, -36), (-2, -48), (-12, -52)], r=-.1, maw=.3, hat=(4, -88, .6), clods=((-36, -1, 1.8), (60, -1, 1.6))), dict(sp=[(12, -2), (16, -20), (6, -36), (-5, -48), (-15, -54)], r=0., maw=.25, brow=.6, eyes=.8, hat=None, tip=.25), dict(sp=BASE['sp'], tip=.06, brow=.2, maw=.35, clods=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sp=[(12, -2), (20, -22), (18, -42), (10, -60), (0, -72)], r=.4, maw=1.3, eyes=1.1, brow=-.8, hat=(26, -106, 1.4), clods=()), dict(sp=[(12, -2), (15, -24), (8, -43), (-4, -58), (-16, -64)], r=.1, maw=1., eyes=.9, hat=(34, -96, 2.6)), dict(sp=[(12, -2), (14, -24), (2, -41), (-16, -48), (-31, -43)], r=.0, maw=.8, eyes=.6, hat=(42, -72, 3.8)), dict(sp=[(12, -2), (12, -23), (-4, -36), (-26, -36), (-42, -23)], w=(11.5, 10.6, 9.8, 9.6, 10), r=-.1, eyes=.4, maw=.6, hat=(48, -38, 5.)), dict(sp=[(12, -2), (9, -20), (-10, -27), (-33, -20), (-51, -9)], r=.1, eyes=.25, maw=.5, hat=(52, -10, 6.1), clods=((-62, -12, 2.), (-40, -18, 1.6))), dict(sp=[(12, -2), (6, -15), (-14, -16), (-37, -10), (-55, -8)], r=.15, maw=.4, eyes=.15, hat=(54, -2, 6.28), clods=((-70, -1, 2.), (-36, -14, 1.6))), dict(sp=[(12, -2), (5, -12), (-15, -11), (-38, -9), (-56, -8)], w=(10.6, 9.6, 9., 8.8, 9.4), maw=.3, eyes=.08, clods=((-70, -1, 2.),)), dict(sp=[(12, -2), (5, -11), (-15, -10), (-38, -8.6), (-56, -8)], eyes=.05))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX - 40, GROUND - 1, 9, 30, 1. if i == 7 else .6, 4, EARTH[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'worm', EYE, SKIN
