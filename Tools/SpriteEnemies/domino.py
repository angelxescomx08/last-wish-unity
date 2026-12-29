"""Dominó Fatal: a whole family of ebony and bone, from the baby to the double six. Their dots are eyes, and if one of them falls they all fall, on you."""
import kit; CANVAS = (300, 172, 176, 146); kit.canvas(*CANVAS)
from kit import *
EBONY = ramp('0a0816', '191831', '2c3054', '4c5884', '8698c0', 'd4e2f0'); BONE = ramp('4c3848', '9a7a70', 'd4b78e', 'f2e2bc', 'fffbea'); BRASS = ramp('40200e', '9c661c', 'e0ac3c', 'fff0a0'); GUM = ramp('2c0614', '7e1a2c', 'cc4440', 'f49478'); JADE = ramp('0c3a24', '1f8a48', '7ae060', 'ecffc0')
PALETTE = EBONY + BONE + BRASS + GUM
#  its five tiles, from the baby to the grandfather: how wide, how tall, how thick, how many eyes, and where each one stands (u: towards her, v: to the right and to the front)
KIN = ((17., 27., 5.4, 1, 58., -9.), (22., 39., 6.6, 2, 42., -7.), (28., 53., 7.8, 3, 22., -2.), (34., 69., 9.2, 5, -1., 5.), (41., 86., 10.8, 6, -27., 14.))
DOTS = {1: ((0, 0),), 2: ((-1, 1), (1, -1)), 3: ((-1, 1), (0, 0), (1, -1)), 5: ((-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)), 6: ((-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1))}
AL, BE = .86, .25                                                  # from where they are looked at: turned, and a little from above
CA, SA, CB, SB = math.cos(AL), math.sin(AL), math.cos(BE), math.sin(BE)
UU, VV, ZZ = np.array([-CA, SA, 0.]), np.array([SA, CA, 0.]), np.array([0., 0., 1.])
Z5 = (0.,) * 5; ROCK, SPIN = (.07, -.05, .045, -.035, .02), (.10, -.08, .06, -.04, .03)
#  fall: how far each one has fallen (1.57 on its face, towards her); rock: how it rocks on its corners; spin: how turned; up; du, dv: moved from its place; eyes, jaw: of each; look; brow
BASE = dict(x=0., fall=Z5, rock=ROCK, spin=SPIN, up=Z5, du=Z5, dv=Z5, eyes=(.80, .72, .66, .62, .58), jaw=(0., 0., .1, .12, .30), look=(-.3, -.1), brow=.9)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); near = np.full((H, W), -9e9); px, py = X - CX - p['x'], Y - GROUND + 12.
    scr = lambda q: (q[0], q[1] * SB - q[2] * CB); see = np.array([0., CB, SB]); lamp = np.array([LX, .55, -LY])
    for k in range(4, -1, -1):
        w, h, th, n, u, v = KIN[k]; g, r, a = p['spin'][k], p['rock'][k], p['fall'][k]; N = UU * math.cos(g) + VV * math.sin(g); A = VV * math.cos(g) - UU * math.sin(g); A, Q = A * math.cos(r) + ZZ * math.sin(r), ZZ * math.cos(r) - A * math.sin(r); C = Q * math.cos(a) + N * math.sin(a); M = N * math.cos(a) - Q * math.sin(a); O = UU * (u + p['du'][k]) + VV * (v + p['dv'][k])
        if a < 0: O = O - N * th + M * th
        O = O - ZZ * min((A * s * w / 2 + C * b * h - M * c * th)[2] for s in (-1, 1) for b in (0, 1) for c in (0, 1)) + ZZ * p['up'][k]
        for name, o, e1, e2, l1, l2, nn in (('front', O - A * w / 2, A, C, w, h, M), ('back', O + A * w / 2 - M * th, -A, C, w, h, -M), ('side', O + A * w / 2, -M, C, th, h, A), ('side', O - A * w / 2 - M * th, M, C, th, h, -A), ('top', O - A * w / 2 + C * h, A, -M, w, th, C), ('top', O - A * w / 2 - M * th, A, M, w, th, -C)):
            if nn @ see < .02: continue
            (ox, oy), (ax, ay), (bx, by) = scr(o), scr(e1), scr(e2); det = ax * by - ay * bx
            if abs(det) < .02: continue
            dx, dy = px - ox, py - oy; s, t = (dx * by - dy * bx) / det, (ax * dy - ay * dx) / det; z = o @ see + s * (e1 @ see) + t * (e2 @ see); m = (s >= 0) & (s <= l1) & (t >= 0) & (t <= l2)
            if not m.any(): continue
            m &= z > near + .05; near[m] = z[m]; li = .34 + .50 * max(0, float(nn @ lamp)); ed = grow(m) & ~m & f.solid; f.flat(ed, EBONY[0]); paint(f, name, m, s, t, l1, l2, li, k, n, p)
    f.p = p; return f
def paint(f, name, m, s, t, w, h, li, k, n, p):
    rim_ = np.minimum(np.minimum(s, w - s), np.minimum(t, h - t))
    if name == 'side':                                             # bone in front, ebony behind, as good ones are made
        f.ink(m, BONE, li + .10 + .22 * (noise(s * .3 + k * 9, t * .9, 4) - .5) - .08 * (t < 3)); f.ink(m & (s > w * .62), EBONY, li + .1); return
    if name == 'top': f.ink(m, BONE, li + .06 + .15 * (noise(s * .4 + k * 5, t * .5, 5) - .5)); f.ink(m & (t > h * .62), EBONY, li); return
    if name == 'back':                                             # nobody ever looks at their backs: they are laughing
        f.ink(m, BONE, li + .12 + .18 * (noise(s * .22 + k * 7, t * .22, 4) - .5)); q = np.hypot((s - w / 2) / (w * .30), (t - h * .50) / (h * .13)); f.ink(m & (rim_ < 1.6), BONE, li - .22); f.flat(m & (q < 1) & (t < h * .52), EBONY[0]); f.flat(m & (q < .8) & (t < h * .50) & (t > h * .45) & (s % 4 > .8), BONE[4])
        for c in (-1, 1): e = np.hypot(s - w / 2 - c * w * .22, t - h * .68); f.flat(m & (e < w * .11) & (e > w * .11 - 1.5) & (t > h * .67), EBONY[0])
        return
    f.ink(m, EBONY, li - .44 + .20 * (np.abs(((s + t * .55) % (w * 1.7)) - w * .52) < w * .09) + .12 * (np.abs(((s + t * .55) % (w * 1.7)) - w * .80) < w * .04) + .14 * t / h + .05 * (noise(s * .2, t * .2 + k * 5, 7) - .5), .25); f.ink(m & (rim_ < 1.3), BONE, li + .06 - .25 * (s > w - 1.3) - .2 * (t < 1.3)); f.flat(m & (rim_ >= 1.3) & (rim_ < 2.1), EBONY[0])
    r = (4.3, 4.1, 4.2, 4.3, 4.6)[k]; gu, gv = w * (.27 if n > 1 else 0), h * (.155 if n < 6 else .165); half = h * .5; j = p['jaw'][k]
    for c, (a, b) in enumerate(DOTS[n]):                           # below, the dots are dots
        q = np.hypot(s - w / 2 - a * gu, t - h * .245 - b * gv * .92); f.ink(m & (q < r * .80), BONE, .74 - .10 * (s - w / 2 - a * gu) / r + .12 * (t - h * .245 - b * gv * .92) / r); f.flat(m & (q >= r * .80) & (q < r * .80 + .9), EBONY[0])
    # the line of the middle: a brass pin for a nose, and a mouth when it is needed
    f.flat(m & (np.abs(t - half) < .8) & (s > 3) & (s < w - 3), BONE[2]); f.flat(m & (t - half > -1.6) & (t - half <= -.8) & (s > 3) & (s < w - 3), EBONY[0])
    if j > .04:
        x = (s - w / 2) / (w * .40); op = np.sqrt(np.clip(1 - x * x, 0, 1)) * h * .16 * j; mo = m & (np.abs(x) < 1) & (t < half + op * .35) & (t > half - op); f.flat(mo, GUM[0]); f.ink(mo & (t < half - op * .45), GUM, .62 - .2 * x); tw = w / (4 + k); tr = np.abs((s % tw) / tw - .5) * 2; tl = (2.2 + k * .55) * (1 - tr) + .5; f.ink(mo & (t > half + op * .35 - tl), BONE, .9); f.ink(mo & (t < half - op + tl * .9), BONE, .74); f.flat(m & (np.abs(x) < 1) & (np.abs(t - half - op * .35 - .6) < .7), BONE[2])
    q = np.hypot(s - w / 2, t - half - (h * .16 * j) * .35 - .4); pr = 1.5 + .28 * k; f.ink(m & (q < pr), BRASS, .62 - .16 * (s - w / 2) / pr + .2 * (t - half) / pr); f.flat(m & (q >= pr) & (q < pr + .8), EBONY[0])
    o = p['eyes'][k]; br = p['brow']                               # above, the dots are eyes
    for c, (a, b) in enumerate(DOTS[n]):
        cx, cy = s - w / 2 - a * gu, t - h * .755 - b * gv * .92; q = np.hypot(cx, cy); R_ = r * (1.42 if n == 1 else 1.); e = m & (q < R_); f.flat(m & (q >= R_) & (q < R_ + 1.), EBONY[0]); f.ink(e, BONE, .92 - .16 * q / R_ + .1 * cy / R_); lx, ly = p['look'][0] * R_, p['look'][1] * R_; qi = np.hypot(cx - lx, cy - ly); f.glow(np.where(e & (qi < R_ * .70), .34 + .34 * (qi > R_ * .46), 0), JADE); f.flat(e & (qi < R_ * .30 + .35), EBONY[0])
        side = (-1 if a > 0 else 1 if a < 0 else 0) if n > 1 else 0; cut = R_ * (2 * o - 1) - br * side * cx * .42 - (.25 * br * R_ if n == 1 else 0); lid = e & (cy > cut); f.ink(lid, EBONY, .52 - .05 * cy); f.flat(e & (np.abs(cy - cut) < .65), EBONY[0])
EYES = BASE['eyes']; JAW = BASE['jaw']; wide = (1.05,) * 5
def plus(a, b, k=1.): return tuple(x + y * k for x, y in zip(a, b))
def idle(i):
    t, b, l, l2, l3 = sway(i); W_ = [math.sin(tau * (t - .13 * k)) for k in range(5)]                    # it goes through them from the baby to the grandfather, as if one were pushing the next
    e = [EYES[k] + .06 * W_[k] for k in range(5)]
    for k, n in enumerate((3, 11, 6, 15, 19)):
        d = i - n
        if 0 <= d <= 2: e[k] = (.40, .04, .45)[d]
    return figure(rock=tuple(ROCK[k] + (.055 - .006 * k) * W_[k] for k in range(5)), up=tuple((1.5 - .1 * k) * max(0, math.sin(tau * (2 * t - .26 * k))) for k in range(5)), fall=tuple(.022 * math.sin(tau * (t - .13 * k) - 1.) for k in range(5)), eyes=tuple(e), jaw=(0., 0., .1 + .06 * l2, .12 + .08 * l3, .30 + .12 * math.sin(tau * 2 * t)), look=(-.3 + (.55 if 20 <= i <= 22 else 0), -.1 + .08 * l))
AT = steps(BASE, None, dict(fall=(-.06, -.08, -.10, -.13, -.16), x=4, eyes=(.6,) * 5, brow=1.2, jaw=(0., 0., 0., 0., .1)), dict(fall=(-.10, -.15, -.19, -.25, -.31), x=9, up=(0., 1., 0., 2., 0.), rock=(.12, -.1, .1, -.07, .05), jaw=(0., 0., .2, .3, .5)), dict(fall=(.0, -.03, -.08, .10, .32), x=9, up=(3., 2., 1., 0., 0.), rock=(.14, -.10, .08, -.02, 0.), eyes=(1.1, 1.1, 1., .7, .6), look=(.35, .35), brow=.2, jaw=(.8, .7, .5, .4, .8)),
    dict(fall=(.48, .52, .58, .64, .74), x=-22, up=(17., 16., 15., 14., 13.), rock=(.05, -.03, .02, -.01, 0.), spin=(.03, -.02, .02, -.01, .01), eyes=wide, look=(-.3, -.2), brow=1.2, jaw=(1.,) * 5), dict(fall=(1.52, 1.37, 1.27, 1.21, 1.17), x=-46, up=Z5, du=(3., 2., 0., -2., -4.), rock=Z5, eyes=(.5,) * 5), dict(fall=(1.52, 1.42, 1.35, 1.30, 1.26), x=-45, up=(0., 0., 1., 2., 3.)), dict(fall=(.42, .52, .66, .78, .90), x=-33, up=(5., 4., 3., 1., 0.), du=Z5, eyes=EYES, look=(-.3, -.1), jaw=(.4, .4, .4, .4, .5), rock=ROCK, spin=SPIN), dict(fall=(-.05, .02, .10, .20, .28), x=-16, up=(3., 2., 2., 0., 0.), jaw=JAW, brow=.9), dict(fall=(0., -.03, -.05, -.04, -.05), x=-4, up=(0., 0., 1., 1., 0.)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); keep = ~f.solid
    if i == 3:                                                     # clack, clack: the grandfather has pushed
        for x, y in ((18, -72), (4, -62)): f.glow(np.where((np.abs(np.hypot(X - CX - x, Y - GROUND - y) - 6) < .8) & (np.abs((np.arctan2(Y - GROUND - y, X - CX - x) + math.pi / 2)) % (tau / 5) < .35), .8, 0), JADE)
    if i == 5: f.glow(blast(CX - 100, GROUND - 12, 25, 1.1, 4, .9) * keep, JADE); dust(f, CX - 82, GROUND - 1, 11, 52, 1.15, 3); sparks(f, [(CX - 100 + math.cos(k * .8) * (30 + 5 * (k % 3)), GROUND - 14 - abs(math.sin(k * .8)) * 26, 1.2) for k in range(8)], JADE)
    if i == 6: dust(f, CX - 82, GROUND - 2, 11, 58, .75, 3)
    f.air &= Y < GROUND + 1; f.lit &= Y < GROUND + 1; return f
# the wall: the grandfather in the middle, the others at his sides, and the baby where it can see
WU, WV, WH = (-11., 8., 28., 49., 76.), (10., -53., -33., 33., -13.), (86., 0., 0., 0., 0.)
CT = steps(BASE, None, dict(rock=(.16, -.14, .12, -.10, .06), eyes=(.4,) * 5, up=(0., 1., 0., 1., 0.), jaw=(.3,) * 5), dict(spin=(1.2, -1., .9, -.7, .5), up=(14., 9., 13., 7., 5.), rock=(-.2, .16, -.12, .10, -.06), eyes=wide, jaw=(.6,) * 5, x=5, du=tuple(q * .2 for q in WU), dv=tuple(q * .2 for q in WV)), dict(spin=(3.4, -2.8, 2.7, -2.3, 1.9), up=(44., 16., 20., 12., 9.), x=12, du=tuple(q * .55 for q in WU), dv=tuple(q * .55 for q in WV), rock=(.2, -.14, .12, -.08, .05)), dict(spin=(5.4, -5.2, 5.2, -5.4, 5.6), up=(94., 4., 3., 2., 7.), x=19, du=tuple(q * .9 for q in WU), dv=tuple(q * .92 for q in WV), jaw=(.8, .2, .2, .2, .6)),
    dict(spin=(6.4, -6.33, 6.3, -6.3, 6.28), up=WH, x=21, du=WU, dv=WV, rock=(.05, 0., 0., 0., 0.), eyes=(1., .7, .7, .6, .5), jaw=(.5, 0., 0., 0., .2), brow=1.2), dict(up=plus(WH, (3., 0., 0., 0., 0.)), rock=(-.08, 0., 0., 0., 0.)), dict(up=WH, rock=(.06, 0., 0., 0., 0.), jaw=(.2, 0., 0., 0., .3)), dict(up=plus(WH, (2., 0., 0., 0., 0.)), rock=(-.04, 0., 0., 0., 0.)), dict(spin=(4., -3.4, 3.4, -2.8, 2.4), up=(52., 14., 16., 9., 6.), x=10, du=tuple(q * .5 for q in WU), dv=tuple(q * .5 for q in WV), eyes=wide, jaw=(.6,) * 5, brow=.6), dict(spin=(.9, -.7, .6, -.4, .3), up=(9., 5., 6., 3., 1.), x=2, du=tuple(q * .08 for q in WU), dv=tuple(q * .08 for q in WV), rock=ROCK, eyes=EYES, jaw=JAW, brow=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); keep = ~f.solid
    if i in (2, 3, 4, 9):                                          # all the noise they make
        for n in range(6): a = n * tau / 6 + i * .7; r = 48 + 4 * (n % 2); x, y = CX + math.cos(a) * r, GROUND - 48 + math.sin(a) * r * .8; f.glow(np.where((np.abs((X - x) * math.sin(a) - (Y - y) * math.cos(a)) < .9) & (np.abs((X - x) * math.cos(a) + (Y - y) * math.sin(a)) < 4 + 2 * (n % 2)), .8, 0) * keep, JADE)
    if i == 5: dust(f, CX - 8, GROUND - 1, 9, 46, .9, 4); f.air &= Y < GROUND + 1
    if 5 <= i <= 8:
        k = i - 5; w = CX - 70 + 34 * k; q = X + (Y - GROUND) * .5; g = f.solid & (np.abs(q - w) < 2.6) & (f.rgb[..., 2] < 100); f.flat(g & ~f.lit, EBONY[4])
        sparks(f, [(CX + math.cos(n * 1.05 + i) * (56 + 4 * (n % 2)), GROUND - 52 + math.sin(n * 1.05 + i) * (46 + 4 * (n % 2)), 1.2) for n in range(7)], JADE); f.lit &= Y < GROUND + 1
    return f
HT = steps(BASE, dict(x=5, fall=(-.62, -.42, -.27, -.17, -.10), spin=(.7, -.3, .2, -.1, .05), up=(12., 6., 3., 1., 0.), rock=(.3, -.2, .1, -.06, .04), eyes=(1.2,) * 5, jaw=(1.,) * 5, look=(.1, .1), brow=-.4), dict(x=10, fall=(-.40, -.52, -.44, -.32, -.22), spin=(1.3, -.5, .3, -.15, .08), up=(16., 9., 5., 3., 1.), eyes=(1.2, 1.2, 1.15, 1.1, 1.)), dict(x=9, fall=(.16, -.2, -.36, -.34, -.27), spin=(.5, -.3, .2, -.1, .05), up=(2., 5., 5., 2., 1.), rock=(-.2, .16, -.1, .05, -.02), jaw=(.5, .6, .7, .7, .6), eyes=(.4, .8, 1., 1., 1.)), dict(x=5, fall=(.08, .14, -.06, -.18, -.20), spin=SPIN, up=(0., 0., 2., 2., 0.), rock=(.12, -.12, .08, -.05, .03), jaw=(0., .1, .2, .3, .4), eyes=(.6, .5, .6, .8, .8), look=(-.3, -.1), brow=.9), dict(x=2, fall=(-.03, .02, .08, .04, -.06), rock=ROCK, up=(0., 0., 0., 1., 0.), eyes=EYES, jaw=JAW), dict(x=1, fall=(.01, 0., .02, .04, .03), up=Z5), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
SHUT = (.02, .05, .05, .05); LOW = (1.57, 1.44, 1.36, 1.31)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=7, fall=(.55, -.10, -.12, -.12, -.10), spin=(.2, -.1, .06, -.04, .03), up=Z5, rock=ROCK, eyes=(.9, 1.1, 1.1, 1.1, 1.1), jaw=(.7, .3, .3, .3, .3), look=(-.32, -.35), brow=-.6), dict(x=6, fall=(LOW[0], .34, -.05, -.08, -.08), eyes=(.02, 1.1, 1.15, 1.15, 1.15), jaw=(0., .8, .4, .3, .3)), dict(fall=(LOW[0], LOW[1], .42, -.04, -.08), jaw=(0., 0., .8, .4, .4)), dict(fall=(LOW[0], LOW[1], 1.0, .38, -.06), jaw=(0., 0., .5, .9, .5)), dict(fall=LOW[:3] + (.98, -.04), jaw=(0., 0., 0., .5, .7)), dict(fall=LOW + (.03,), jaw=(0., 0., 0., 0., .5), eyes=(0., 0., 0., 0., 1.2), look=(-.2, -.45)), dict(fall=LOW + (.10,), eyes=(0., 0., 0., 0., .9), look=(-.36, 0.), jaw=(0., 0., 0., 0., .1), brow=-1.), dict(fall=LOW + (-.24,), eyes=(0., 0., 0., 0., .55), look=(-.2, .3), jaw=(0., 0., 0., 0., .35)), dict(fall=LOW + (-.95,), eyes=(0., 0., 0., 0., .3), jaw=(0., 0., 0., 0., .5)), dict(fall=LOW + (-1.57,), eyes=(0., 0., 0., 0., .05), jaw=(0., 0., 0., 0., 0.)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5, 6, 7): k = i - 4; dust(f, CX - 44 + 10 * k, GROUND - 1, 5 + k, 16 + 5 * k, .7 + .1 * k, 3 + i)
    if i in (11, 12): dust(f, CX + 34, GROUND - 6, 8, 34, 1.1 - .4 * (i - 11), 6)
    f.air &= Y < GROUND + 1; f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'totem', JADE, BONE
