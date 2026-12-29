"""Jabalí de Remaches: he goes forward. He was not given anything else. The stripes on his forehead are there because somebody, once, stood in front."""
import kit; CANVAS = (330, 160, 200, 138); kit.canvas(*CANVAS)
from kit import *
IRON = ramp('0a0c1e', '1a2348', '304478', '4f6ca6', '86a4d0', 'd8e8f6'); HULL = ramp('0a1420', '16303e', '2c5460', '54868c', '92bcb8'); OXIDE = ramp('260e18', '5e2426', '9c4836', 'd4825a', 'f4bc90'); TUSK = ramp('3a3e58', '8a94aa', 'd4dce2', 'ffffff'); STRIPE = ramp('3a2410', '9a6414', 'eab022', 'ffe87a'); BRASS = ramp('40240e', '9c6a1e', 'e4b448', 'fff4b0'); TAR = ramp('07060e', '1a1722', '322c3a', '564c58')
EYE = ramp('5a0a18', 'd02420', 'ff6e34', 'ffcc70', 'fff8dc'); STEAM = ramp('4c5674', '7c88a4', 'b0bccc', 'e4ecf0')
S_ = .85          # his size on the paper
PALETTE = IRON + HULL + OXIDE + TUSK + STRIPE + BRASS + TAR + STEAM
#  o, r: where the body is and its turn (nose down < 0); gap: how far the plates breathe; hd: how the head moves and turns; jaw; hooves: near front, far front, near back, far back; tail: how the spring swings and how long it is; lamp; heat: what burns inside; jets: steam from the nose
BASE = dict(o=(0., 0.), r=0., gap=0., hd=(0., 0., 0.), jaw=.1, eyes=.9, nf=(-22., 0.), ff=(-11., -1.), nb=(29., 0.), fb=(40., -1.), tail=(0., 1.), lamp=.15, heat=.4, ear=0., jets=(), nails=0., pops=(), press=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); fl = lambda y: min(GROUND + .4, y); B_ = about((4, -34), p['r'], p['o']); pr = p['press']; P = lambda *L: [(CX + b[0] * S_, fl(GROUND + b[1] * S_)) + tuple(b[2:]) for b in (B_((q[0], q[1] + pr * max(0, -34 - q[1]) * .30) + tuple(q[2:])) for q in L)]; g = p['gap'] * 1.6
    scuff = lambda s_: .15 * (noise(X * .28 + s_ * 7, Y * .28, 9) - .5) - .22 * (noise(X * .09 + Y * .02 + s_, Y * .5, 21) > .80)
    def rivet(x, y, r=1.5): f.orb(x, y, r, r * .95, BRASS, .12)
    def leg(top, foot, lo, back):                                 # short, like the legs of a stove
        a = P(top)[0]; x, y = CX + foot[0] * S_, fl(GROUND + foot[1] * S_); lift = max(0, -foot[1]) / 10; k = ((a[0] + x) / 2 + (4 if back else -2.6) - 2 * lift, (a[1] + y) / 2 - (1 if back else 0)); h = (x + (3 if back else 1.) + 2 * lift, y - 8)
        f.limb([a, ((a[0] + k[0]) / 2 - (2 if back else 0), (a[1] + k[1]) / 2), k, h, (x + .6, y - 4)], (7.8, 6.8, 4.6, 3.3, 3.3), HULL, lo, lambda q, d: scuff(3) - .3 * (np.abs(q - .62) < .025), n=44); q = curve([k, h], .75); f.limb([(q[0] - 3., q[1] + .8), (q[0] + 3., q[1] - .4)], (1.4, 1.4), BRASS, lo - .02, n=12)
        c, s = math.cos(.5 * lift), math.sin(.5 * lift); K = lambda *L: [(x + u * c + v * s, fl(y - u * s + v * c)) for u, v in L]; f.form(K((-5.6, .4), (-3.6, -5), (3.4, -5), (4.8, .4)), TAR, 2, lo + .22); f.stroke(K((-1.2, -4), (-1.8, 0)), TAR[0], .7)
    leg((-10, -20), p['ff'], -.24, False); leg((36, -24), p['fb'], -.24, True)
    # the tail: a spring, naturally
    a = P((43, -36))[0]; sw, ln = p['tail']; n = 5; S = [(a[0] + (k * 2.3 * ln + 1.) , a[1] - 1 + (4.4 - .4 * k) * (1 if k % 2 else -1) - k * sw * 1.2 - k * .6) for k in range(n + 1)]; f.limb([a] + S, (1.5, 1.5, 1.4, 1.3, 1.2, 1.1, 1.), TUSK, -.06, n=80)
    # belly, and the grate where you can see that he is lit
    f.form(P((-26, -26), (-22, -14), (0, -10), (24, -12), (40, -22), (30, -36), (-10, -40)), TAR, 8, .06)
    def plate(L, R, s_, xs, lo=0.):
        m = f.form(P(*L), R, 9, lo + .03, 0., add=scuff(s_)); return m
    #                      from the rump to the shoulders, each plate over the next
    m = plate(((27 + 2 * g, -53), (37 + 2 * g, -50), (45 + 2 * g, -38), (43 + 2 * g, -24), (34 + 2 * g, -17), (24 + 2 * g, -18), (21 + 2 * g, -36)), HULL, 1, 0)
    for y in (-46, -36, -26): rivet(*P((40.4 + 2 * g - abs(y + 36) * .22, y))[0])
    m = plate(((12 + g, -61), (24 + g, -59), (32 + g, -50), (34 + g, -34), (30 + g, -18), (20 + g, -13.6), (8 + g, -14), (5 + g, -38)), IRON, 2, 0, -.02)
    for y in (-52, -42, -32, -22): rivet(*P((30.6 + g - abs(y + 38) * .12, y))[0])
    leg((30, -22), p['nb'], .03, True); f.form(P((22, -34), (32, -37), (40, -31), (40, -21), (32, -14), (23, -19)), OXIDE, 6, .04, 0., add=scuff(5)); [rivet(*P(q)[0], 1.4) for q in ((25.4, -30), (36, -32), (36.4, -20), (26, -20.4))]          # a patch of another colour: he has been repaired
    m = plate(((-8, -68), (6, -68), (16, -60), (20, -44), (18, -24), (10, -12), (-4, -10), (-10, -40)), HULL, 3, 0)
    for y in (-60, -49, -38, -27, -17): rivet(*P((15.6 - abs(y + 40) ** 1.3 * .10, y))[0])
    # bristles: nails, and not all of them went in straight
    N = [(-33, -58, -.75, 7), (-27.6, -64, -.45, 9), (-20.6, -69, -.30, 11), (-13, -71.4, -.02, 12), (-5.4, -71, .10, 10), (2, -68.6, .36, 11), (9.4, -64.6, .34, 9), (17, -59.4, .60, 9), (24.4, -57, .55, 7), (31.6, -51.6, .85, 6)]
    for k, (x, y, d, L) in enumerate(N): L *= 1 + .16 * p['nails']; d += .10 * math.sin(k * 2.3) - .1 * p['nails']; a, b, c = P((x, y + 3), (x + math.sin(d) * L, y - math.cos(d) * L), (x + math.sin(d) * (L + 1.5), y - math.cos(d) * (L + 1.5))); f.limb([a, b], (1.5, 1.3), TUSK, -.10 - .1 * (k % 2), n=14); u = p['r'] + d; f.limb([(c[0] - 3 * math.cos(u), c[1] - 3 * math.sin(u)), (c[0] + 3 * math.cos(u), c[1] + 3 * math.sin(u))], (1.3, 1.3), TUSK, -.02, n=10)
    m = plate(((-26, -66), (-14, -73), (-2, -70), (5, -58), (7, -38), (1, -17), (-12, -10), (-26, -15), (-34, -32), (-35, -52)), IRON, 4, 0, .02)
    for q in ((1.6, -56), (3.4, -46), (3.4, -36), (.8, -26), (-5, -17.4), (-15, -14.6)): rivet(*P(q)[0], 1.7)
    q = P((-9, -41))[0]; k = f.solid & (np.abs(X - q[0]) < 5.6) & (np.abs(Y - q[1]) < 5.2) & (np.abs(X - q[0]) + np.abs(Y - q[1]) < 9); e = grow(k) & ~k; f.flat(k, TAR[0]); f.flat(e, IRON[0]); h = p['heat']; b = k & ((np.floor(Y - q[1] + 60) % 4) < 2); f.glow(np.where(b, h * (1.15 - np.hypot(X - q[0], (Y - q[1] - 2) * 1.2) / 11) * (.75 + .5 * noise(X * .5, Y * .5 + h * 9, 5)), 0), EYE); f.flat(k & ((np.floor(Y - q[1] + 60) % 4) >= 2), IRON[2])
    f.stroke(P((-22, -64), (-15, -52), (-15, -36), (-21, -22)), IRON[1], .8, m); f.stroke(P((-20.8, -63), (-13.8, -52), (-13.8, -36), (-19.8, -22)), IRON[4], .5, m); f.stroke(P((-10, -63), (-5, -58), (-7, -54)), IRON[0], .6, m)
    leg((-17, -20), p['nf'], .05, False)
    # head: a wedge with a face behind it
    dx, dy, hr = p['hd']; H0 = about((-26, -38), hr, (dx, dy)); K = lambda *L: P(*[H0((q[0] - 26, q[1] - 38) + tuple(q[2:])) for q in L]); j = p['jaw'] * 7; ea = p['ear']
    f.form(K((-9, -15), (-15, -24 + 5 * ea), (-9, -27 + 7 * ea, 1), (-2, -20 + 4 * ea), (0, -13)), IRON, 2, -.18)
    f.limb(K((-30, 7), (-40, 14), (-50, 9), (-52, -4), (-49, -12)), (3., 3.4, 3., 2., .6), TUSK, -.20, n=40)
    f.form(K((-34, 9), (-33, 14 + j), (-24, 19 + j), (-8, 18 + j * .5), (4, 9), (-6, 5)), HULL, 4, -.08, 0., add=scuff(7))
    if j > .6: f.flat(ring(K((-35, 6), (-32, 12 + j * .9), (-20, 14 + j * .8), (-5, 10), (-8, 5))), TAR[0]); f.teeth(K((-31, 14 + j))[0], K((-12, 14.4 + j * .6))[0], 5, -4, TUSK, .8); f.glow(np.where(ring(K((-28, 7), (-26, 11 + j * .6), (-14, 11 + j * .5), (-10, 7))), p['heat'] * .7 * (.6 + .6 * noise(X * .4, Y * .4, 3)), 0), EYE)
    h = f.form(K((7, -10), (-2, -18), (-13, -16), (-24, -9), (-35, -4), (-40, 0), (-40, 9), (-32, 12), (-18, 11), (-6, 13), (6, 9), (10, 0)), IRON, 8, .06, 0., add=scuff(8))
    f.stroke(K((-16, 11), (-19, 4), (-15, -2)), IRON[1], .8, h); f.stroke(K((-14.8, 10.6), (-17.8, 4), (-13.8, -2)), IRON[4], .5, h); f.stroke(K((-32, 6), (-24, 6.6), (-19, 9)), IRON[0], .7, h); f.stroke(K((-34, -1), (-26, -4)), IRON[5], .7, h)
    for q in ((-34, 3.4), (-28, 1.6), (-22, .8), (-11, 8.6), (-3, 9.4), (4, 5)): rivet(*K(q)[0], 1.4)
    # the end of the nose is the flange of a pipe
    m = f.form(K((-38, -5), (-42, -5.4), (-46, -1), (-46.6, 5), (-44, 11), (-40, 12.4), (-37, 9), (-36, 2)), OXIDE, 3, .12); f.stroke(K((-39.4, -4), (-38.4, 3), (-40, 10.6)), OXIDE[0], .7, m)
    for u, v in ((-43.4, 1), (-42.6, 6.8)): q = K((u, v))[0]; f.flat(np.hypot((X - q[0]) / 1.4, (Y - q[1]) / 1.7) < 1, TAR[0])
    # forehead: beware
    m = f.form(K((3, -19, 1), (-10, -20.6), (-24, -13), (-31, -6.6, 1), (-23, -2.6), (-10, -7.6), (3, -11.4, 1)), STRIPE, 4, .12, .1); u = (X - CX) * math.cos(p['r'] + hr) + (Y - GROUND) * math.sin(p['r'] + hr); v = -(X - CX) * math.sin(p['r'] + hr) + (Y - GROUND) * math.cos(p['r'] + hr); z = K((0, 0))[0]; o = (z[0] - CX) * math.cos(p['r'] + hr) + (z[1] - GROUND) * math.sin(p['r'] + hr); w = -(z[0] - CX) * math.sin(p['r'] + hr) + (z[1] - GROUND) * math.cos(p['r'] + hr); st = m & (((u - o) * .9 + (v - w) * .9 + 200) % 10 < 4.6); f.ink(st, TAR, relief(m, 4) + .12); f.ink(m & (noise(X * .4 + 7, Y * .4, 17) > .80), IRON, relief(m, 4))
    for q in ((-1, -15.4), (-25, -8)): rivet(*K(q)[0], 1.5)
    # eye: a lamp behind a slit
    q = K((-13, -2.4))[0]; f.flat((np.hypot((X - q[0]) / 6., (Y - q[1]) / 4.6) < 1) & h, IRON[0]); f.eye(q[0], q[1], 5., 3.8, EYE, p['eyes'], -.42 - .2 * hr, TAR[0], look=(-1.4, .5), cut=h, k=1.35); f.stroke(K((-19, -4), (-12, -6.6), (-6, -7.4)), IRON[4], .6, h)
    if p['eyes'] > .3: f.flat((np.abs(X - q[0] + 1.6) < .8) & (np.abs(Y - q[1] - .3) < 1.7), EYE[0])
    f.form(K((-1, -13), (-3, -25 + 6 * ea), (4, -31 + 9 * ea, 1), (9, -21 + 5 * ea), (8, -10)), IRON, 3, .12); f.form(K((2, -14), (1, -22 + 6 * ea), (4, -27 + 8 * ea, 1), (6, -20 + 5 * ea), (5.6, -13)), OXIDE, 2, -.06)
    # tusk, the good one, and the lamp that gives notice
    f.limb(K((-24, 9), (-32, 17), (-44, 14), (-49, 2), (-47, -8)), (3.4, 4.2, 3.6, 2.4, .6), TUSK, .04, n=46); q = curve(K((-24, 9), (-32, 17), (-44, 14), (-49, 2), (-47, -8)), .08); f.limb([(q[0] - 1.4, q[1] - 3.6), (q[0] + 2.4, q[1] + 3.6)], (1.8, 1.8), BRASS, .05, n=12)
    lp = p['lamp']; a, b = K((-10, -21), (-10.6, -25)); f.limb([a, b], (3.2, 2.8), BRASS, .0, n=10); f.orb(b[0], b[1] - 2.4, 3.2, 3.4, OXIDE, .05); f.glow(np.clip(1.15 - np.hypot(X - b[0] + .6, Y - b[1] + 3) / 3.3, 0, 1) * (np.hypot(X - b[0], Y - b[1] + 2.4) < 3.3) * (.35 + .75 * lp), EYE); f.lampat = (b[0], b[1] - 2.4)
    s = f.solid.copy()
    for k, (t, w) in enumerate(p['jets']): a = K((-46, 2 + 5 * k))[0]; d = math.pi - .10 + .5 * k + p['r'] + hr; f.smoke([(a[0] + math.cos(d) * (4 + 15 * t) * (.4 + .6 * n), a[1] + math.sin(d) * (4 + 15 * t) * (.4 + .6 * n) - 3 * t * n, (1.4 + 3.4 * n * (.4 + t)) * w, 1.) for n in (0, .33, .66, 1.)], STEAM, seed=k + 3)
    for x, y in p['pops']: rivet(CX + x, fl(GROUND + y) - 1.6, 1.8)
    f.snout = K((-46, 4))[0]; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); z = .5 < t < .92; u = (t - .5) / .14 if z else 0.; sc = max(0., math.sin(tau * u)) if z else 0.; bk = -max(0., -math.sin(tau * u)) if z else 0.; k = (t - .12) / .3          # steam; then he scrapes the floor, three times, as is polite
    f = figure(o=(.3 * l - (1.2 if z else 0), -.5 * b), r=-.012 * l - (.03 if z else 0), gap=.5 + .5 * b, hd=(-.4 * l2, .8 * l2 + (1.6 if z else 0), .02 * l2 - (.05 if z else 0)), nf=(-22 + 7 * sc + 3 * bk, -5. * abs(math.cos(tau * u)) * (u % 1 > .5) if z else 0.), tail=(.5 * math.sin(tau * 3 * t), 1. + .10 * l3), lamp=.15 + .1 * l, heat=.4 + .18 * b, ear=.7 if i in (8, 9) else 0., jaw=.1 + .1 * max(0, l2), eyes={3: .4, 4: .1, 5: .5}.get(i, .9), jets=((k, 1 - k), (k, .9 - .9 * k)) if 0 < k < 1 else ())
    if z and u % 1 < .5: sparks(f, [(CX - 17 + 4 * n + 6 * (u % 1), GROUND - 1 - (n * 5) % 7 * (u % 1) * 2, 1.1) for n in range(4)], EYE)
    return f
AT = steps(BASE, None, dict(o=(6, 0), r=-.03, hd=(1, 2, -.08), nf=(-14, -3), ff=(-4, -1), jaw=.2, lamp=.8, heat=.6, ear=.5, tail=(.4, .8), jets=((.3, .6), (.3, .5))), dict(o=(14, 3), r=-.06, gap=-.8, hd=(4, 4, -.16), nf=(-6, 0), ff=(4, -1), nb=(35, 0), fb=(46, -1), lamp=.2, heat=.8, ear=.9, press=-.12, tail=(-.4, .6), jets=((.6, .8), (.6, .7))), dict(o=(21, 5), r=-.10, gap=-1.4, hd=(7, 5, -.24), nf=(2, 0), ff=(12, -1), nb=(38, 0), fb=(49, -1), lamp=1., heat=1., press=-.2, tail=(.5, .45), nails=.6, jets=((.9, 1.), (.9, .9))),
    dict(o=(-38, -5), r=.05, gap=1.6, hd=(-5, 2, -.10), nf=(-78, -9), ff=(-62, -13), nb=(8, -10), fb=(22, -5), press=0., lamp=1., ear=1.2, jaw=.2, tail=(.2, 1.7), nails=1., jets=()), dict(o=(-76, -1), r=.09, gap=-1.6, hd=(3, -4, .22), nf=(-92, 0), ff=(-80, -1), nb=(-38, -7), fb=(-26, -11), jaw=.9, tail=(-1.2, .7), eyes=1., nails=1.2), dict(o=(-71, 0), r=.02, gap=.8, hd=(2, 0, .10), nf=(-88, 0), ff=(-76, -1), nb=(-40, 0), fb=(-29, -1), jaw=.5, eyes=.35, tail=(1.2, 1.2), nails=.3, lamp=.1, heat=.5, ear=-.2),
    dict(o=(-50, -1), r=-.02, gap=0., hd=(0, 1, 0), nf=(-72, -4), ff=(-56, 0), nb=(-22, 0), fb=(-8, -4), eyes=.7, jaw=.2, tail=(-.6, 1.), nails=0., jets=((.4, .7), (.4, .6))), dict(o=(-24, -1), hd=(0, 1, -.02), nf=(-44, 0), ff=(-35, -4), nb=(3, -4), fb=(16, 0), eyes=.9, tail=(.5, 1.), jets=((.8, .4), (.8, .3))), dict(o=(-6, -.4), hd=(0, 0, 0), r=0., nf=(-29, -2), ff=(-16, -1), nb=(25, 0), fb=(36, -2), jaw=.1, tail=(-.2, 1.), jets=(), lamp=.15, heat=.4, ear=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 1: sparks(f, [(CX - 10 + 5 * n, GROUND - 1 - (n * 5) % 6, 1.1) for n in range(4)], EYE)
    if i == 3: dust(f, CX + 24, GROUND - 1, 6, 20, .8, 3)
    if i in (4, 5):                                               # he does not turn: straight lines, all of them
        hot = np.zeros((H, W)); x0 = CX + (4 if i == 4 else -28)
        for n, (y, L) in enumerate(((-58, 44), (-49, 62), (-38, 52), (-27, 70), (-16, 56), (-7, 40))): L *= 1 if i == 4 else .7; q = (X - x0 - 8 * (n % 3)) / L; hot = np.maximum(hot, np.where((q > 0) & (q < 1) & (np.abs(Y - GROUND - y) < 1.2 * (1 - q) + .3), .8 * (1 - q), 0))
        f.glow(hot * (~f.solid), STEELARC); dust(f, CX + (28 if i == 4 else 0), GROUND - 1, 9, 30, 1.1 if i == 4 else .8, i)
    if i in (5, 6):
        x, y = f.snout; f.glow(blast(x - 11, y - 3, 25 if i == 5 else 23, 1.15 if i == 5 else .45, 2 + i, 1.05) * (~f.solid), EYE); sparks(f, [(x - 10 + (22 + 5 * (i - 5)) * math.cos(n * .75 + 1.6), y - 3 + (22 + 5 * (i - 5)) * math.sin(n * .75 + 1.6), 1.2) for n in range(9)], EYE)
    if i in (6, 7): sparks(f, [(CX - 78 + 17 * i - 102 + 15 * math.cos(n * tau / 4 + i), GROUND - 68 + 4 * math.sin(n * tau / 4 + i), 1.3) for n in range(4)], STRIPE)      # and if somebody stops him, he sees rivets
    return f
CT = steps(BASE, None, dict(hd=(0, 3, -.10), lamp=1., nf=(-29, -7), jaw=.2, ear=-.2), dict(hd=(1, 5, -.16), lamp=.1, nf=(-10, 0), gap=-.6, r=-.03, heat=.7), dict(lamp=1., nf=(-30, -8), heat=.8), dict(o=(1, 3), hd=(3, 6, -.22), lamp=1., nf=(-9, 0), gap=-1.5, r=-.05, heat=1., press=-.10, nails=.7, eyes=1., jets=((.3, .8), (.3, .7))), dict(lamp=.2, nf=(-28, -7), nails=1., heat=.85, jets=((.6, .9), (.6, .8))), dict(lamp=1., nf=(-9, 0), nails=1.2, heat=1., jets=((.9, .7), (.9, .6))), dict(lamp=.2, nf=(-28, -7), heat=.85, jets=((.4, .8), (.4, .7))), dict(lamp=1., nf=(-9, 0), heat=1., jets=((.8, .7), (.8, .6))), dict(o=(1, 0), hd=(0, 2, -.06), lamp=.4, nf=(-24, -4), gap=.6, r=0., press=.08, nails=.4, heat=.7, jets=()), dict(new=1, o=(0, -1), gap=.8, lamp=.5, press=.04, hd=(0, -1, .03)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); s = f.solid.copy(); lp = CT[i]['lamp']; x, y = f.lampat
    if lp > .8:                                                   # the lamp goes round: it is only fair
        an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); w = np.abs(((an * 8 / tau + .25 * (i % 2)) % 1) - .5); f.glow(np.maximum(np.where(d < 11, .62 - d / 24, 0), np.where((d > 12) & (d < 19 + 2 * (i % 2)) & (w < 1.5 / np.maximum(d, 1)), .8, 0)) * ~s, EYE)
    if i in (2, 4, 6, 8): dust(f, CX + 14, GROUND - 1, 7, 18, .9, i); sparks(f, [(CX - 4 + 5 * n, GROUND - 2 - (n * 7 + i) % 13, 1.3) for n in range(6)], EYE)
    if i in (5, 7, 9): dust(f, CX + 32, GROUND - 3, 6, 18, .7, i)
    if 4 <= i <= 8: g = (X - CX) * .8 + (Y - GROUND + 40) * .6; f.flat(f.solid & s & (np.abs(g + 52 - 26 * (i - 4)) < 1.5) & (Y < GROUND - 10), IRON[5])
    return f
HT = steps(BASE, dict(o=(17, -8), r=.17, gap=2.4, hd=(4, -7, .30), jaw=1.1, eyes=.2, nf=(-10, -15), ff=(3, -12), nb=(43, 0), fb=(54, -1), tail=(1.6, 1.4), ear=1., lamp=1., nails=1.4, pops=((-50, -48), (-58, -34), (-44, -62), (-36, -70))), dict(o=(28, -10), r=.23, gap=3., hd=(5, -8, .36), jaw=1.3, eyes=.1, nf=(2, -20), ff=(15, -17), nb=(53, 0), fb=(64, -1), tail=(-1.6, 1.8), lamp=0., pops=((-64, -44), (-76, -26), (-58, -66), (-46, -80))), dict(o=(25, -2), r=.04, gap=-.8, hd=(2, 2, .04), jaw=.4, eyes=.4, nf=(4, 0), ff=(15, -1), nb=(52, 0), fb=(63, -1), tail=(1., .8), lamp=.6, nails=.3, ear=.4, pops=((-72, -16), (-88, -4), (-68, -34), (-54, -52))), dict(o=(18, 1), r=-.03, gap=.6, hd=(1, 3, -.10), jaw=.1, eyes=.8, nf=(-4, 0), ff=(7, -3), nb=(47, 0), fb=(58, -3), tail=(-.6, 1.1), lamp=.2, nails=0., ear=0., pops=((-76, 0), (-92, 0), (-72, -8), (-58, -12)), jets=((.4, .8), (.4, .7))), dict(o=(10, 0), r=0., gap=0., hd=(0, 1, -.04), nf=(-12, -3), ff=(-1, -1), nb=(39, -3), fb=(50, -1), tail=(.3, 1.), jets=((.8, .4), (.8, .3)), pops=((-76, 0), (-92, 0))), dict(new=1, o=(2, 0), hd=(0, .6, -.02), nf=(-20, 0), ff=(-9, -1), nb=(31, 0), fb=(42, -1), tail=(-.1, 1.), pops=((-76, 0),)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], jets=((.5, 1.), (.5, .9)), pops=((-72, 0), (-88, 0), (-60, 0))), dict(o=(20, 2), r=-.04, gap=1., hd=(0, 5, -.16), jaw=.3, eyes=.6, nf=(-2, 0), ff=(10, -1), nb=(48, 0), fb=(59, -1), lamp=1., heat=.8, tail=(.6, .9), jets=((.8, .9), (.8, .8)), ear=.4), dict(o=(18, 7), r=-.20, gap=1.4, hd=(-2, 4, -.16), jaw=.5, eyes=.4, nf=(-22, 0), ff=(-10, -1), lamp=.2, heat=.5, tail=(1., 1.2), jets=()), dict(o=(14, 7), r=-.36, hd=(-2, -3, .10), nf=(-34, -2), ff=(-20, -1), nb=(44, -4), fb=(56, -4), jaw=.7, eyes=.3, lamp=1., heat=.3, tail=(.2, 1.8), nails=.7, ear=1.), dict(o=(14, 6), r=-.38, tail=(1.4, 1.4), lamp=.2, eyes=.2, heat=.2, jaw=.6), dict(o=(16, 14), r=-.12, hd=(-2, 3, .02), nf=(-42, -3), ff=(-28, -3), nb=(60, -3), fb=(68, -4), gap=2.6, tail=(-2., 2.2), eyes=.12, lamp=.7, heat=.12, nails=1.6, jaw=.3), dict(o=(16, 17), r=-.04, hd=(-2, 3, .0), gap=-1., nf=(-44, -3), ff=(-32, -3), nb=(62, -3), fb=(70, -4), tail=(1.6, 1.), eyes=.05, lamp=.1, heat=.06, nails=-.4, press=-.10, jaw=.15), dict(tail=(-1., 1.6), lamp=0., heat=0., eyes=0.), dict(tail=(.5, 1.2)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX - 40, GROUND - 1, 6, 18, .8 if i == 5 else .5, 3)
    if i in (8, 9): dust(f, CX + 14, GROUND - 1, 12, 62, 1.1 if i == 8 else .7, 4)
    if 3 <= i <= 10:                                              # all the steam he had left, out through the seams
        k = i - 3; f.smoke([(CX + x * .85 + 2.5 * math.sin(n * 1.2 + j + i), GROUND + y - 5 * n - k, (1.6 + .9 * n) * max(0, 1 - k / 9), 1.) for j, (x, y) in enumerate(((14, -58), (34, -52), (50, -42))) for n in range(5)], STEAM, seed=i)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bronzebull', EYE, IRON
